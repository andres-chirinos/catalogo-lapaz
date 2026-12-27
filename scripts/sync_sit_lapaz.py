#!/usr/bin/env python3
"""Pipeline mantenible de sincronización, extracción y empaquetado ODKN v0.4 para el Portal Estadístico de La Paz (SIT).

Uso:
  python3 scripts/sync_sit_lapaz.py index [--dry-run] [--insecure]
  python3 scripts/sync_sit_lapaz.py sync-datos-abiertos [--dab-id ID | --all] [--dry-run] [--insecure]
  python3 scripts/sync_sit_lapaz.py extract-cuadro <cdr_id> [--out-dir DIR] [--insecure]
  python3 scripts/sync_sit_lapaz.py build-bundle --out-dir DIR --title TITLE --base-uri URI --chapters 1,2,4 [--insecure]
"""

from __future__ import annotations

import argparse
import concurrent.futures
import csv
import datetime as dt
import hashlib
import io
import json
import re
import ssl
import sys
import unicodedata
import urllib.request
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
KNOWLEDGE_DIR = REPO_ROOT / "knowledge"
SIT_BASE = "https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/"
ANUARIO_ABIERTO_DEFAULT = 4


def make_ssl_context(insecure: bool) -> ssl.SSLContext | None:
    if insecure:
        return ssl._create_unverified_context()
    return None


def http_json(path: str, payload: dict | None = None, *, insecure: bool = False, timeout: int = 45, retries: int = 3):
    import time
    url = SIT_BASE + path.lstrip("/")
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    headers = {"Content-Type": "application/json"} if payload is not None else {}
    last_exc = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, data=data, headers=headers)
            with urllib.request.urlopen(req, context=make_ssl_context(insecure), timeout=timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except Exception as exc:
            last_exc = exc
            if attempt + 1 < retries:
                time.sleep(1.5 * (attempt + 1))
    raise last_exc


def http_bytes(path: str, *, insecure: bool = False, timeout: int = 60) -> bytes:
    url = SIT_BASE + path.lstrip("/")
    req = urllib.request.Request(url)
    with urllib.request.urlopen(req, context=make_ssl_context(insecure), timeout=timeout) as resp:
        return resp.read()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def norm_title(s: str) -> str:
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\b(19|20)\d{2}\b.*", "", s)
    s = re.sub(r"[^a-z0-9]+", " ", s).strip()
    return s


def slugify(s: str, max_len: int = 75) -> str:
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s[:max_len].rstrip("-")


def clean_cell(val) -> str:
    if val is None:
        return ""
    s = str(val).replace("\r\n", " ").replace("\n", " ").replace("\r", " ")
    return re.sub(r"\s+", " ", s).strip()


def flatten_ll(ll_items: list) -> list[str]:
    """Flatten SIT row-label hierarchy (ll[].t + nested ll[].st) preserving parent context."""
    labels: list[str] = []
    for item in ll_items or []:
        if isinstance(item, dict):
            parent = clean_cell(item.get("t") or item.get("n") or "")
            sub = item.get("st") or []
            if sub:
                # Some SIT tables include the parent row itself, others only children;
                # we record parent first, then "parent > child" for nested items.
                labels.append(parent)
                for s in sub:
                    child = clean_cell(s.get("t") if isinstance(s, dict) else s)
                    labels.append(f"{parent} > {child}" if parent and child else (child or parent))
            else:
                labels.append(parent)
        else:
            labels.append(clean_cell(item))
    return labels


def parse_cdr_data(payload: dict) -> tuple[list[str], list[list[str]]]:
    """Parse SIT cuadro JSON (`cdr_data`) into clean (headers, rows).

    Handles both:
    - Listing tables (`t == 'E'` or empty `ll`): columns from `v` via `l`, rows from `a[].d`.
    - Statistical time-series / cross-tab tables (`ll` non-empty): tidy long format with
      real row-dimension name (`v['v1']`), real row labels (`ll`), `gestion` (`a[].g`),
      optional sub-column (`lb`), and `valor`.
    """
    cd = payload.get("cdr_data")
    if not isinstance(cd, dict):
        return [], []

    v_map = cd.get("v") if isinstance(cd.get("v"), dict) else {}
    l_list = cd.get("l") if isinstance(cd.get("l"), list) else []
    ll_list = cd.get("ll") if isinstance(cd.get("ll"), list) else []
    lb_list = cd.get("lb") if isinstance(cd.get("lb"), list) else []
    a_blocks = cd.get("a") if isinstance(cd.get("a"), list) else []
    table_type = str(cd.get("t") or "").strip()

    if not a_blocks:
        return [], []

    # Case 1: Listing / flat table (e.g. Chapter 4 Anexos with t == 'E' or no ll)
    if table_type == "E" or not ll_list:
        col_headers: list[str] = []
        for idx, col in enumerate(l_list):
            key = col.get("t") if isinstance(col, dict) else str(col)
            h = clean_cell(v_map.get(key, key))
            col_headers.append(h or f"col_{idx + 1}")

        rows: list[list[str]] = []
        for blk in a_blocks:
            if not isinstance(blk, dict):
                continue
            for r in blk.get("d") or []:
                if isinstance(r, list):
                    rows.append([clean_cell(c) for c in r])
                else:
                    rows.append([clean_cell(r)])

        if not rows:
            return [], []
        max_cols = max(len(r) for r in rows)
        if not col_headers:
            col_headers = [f"col_{i + 1}" for i in range(max_cols)]
        elif len(col_headers) < max_cols:
            col_headers.extend([f"col_{i + 1}" for i in range(len(col_headers), max_cols)])
        elif len(col_headers) > max_cols:
            col_headers = col_headers[:max_cols]

        # Ensure unique, non-empty column names
        seen: dict[str, int] = {}
        uniq_headers: list[str] = []
        for h in col_headers:
            base = h or "columna"
            n = seen.get(base, 0) + 1
            seen[base] = n
            uniq_headers.append(base if n == 1 else f"{base}_{n}")

        padded_rows = [r + [""] * (max_cols - len(r)) for r in rows]
        return uniq_headers, padded_rows

    # Case 2: Statistical time-series / cross-tab table
    dim_name = clean_cell(v_map.get("v1", "")) or "categoria"
    row_labels = flatten_ll(ll_list)
    sub_cols = [clean_cell(x[0] if isinstance(x, list) and x else x) for x in lb_list]
    has_named_subcols = any(bool(s) for s in sub_cols) and len(sub_cols) > 1

    headers = ["gestion", dim_name, "subcategoria", "valor"] if has_named_subcols else ["gestion", dim_name, "valor"]
    rows = []
    for blk in a_blocks:
        if not isinstance(blk, dict):
            continue
        gestion = clean_cell(blk.get("g") or "")
        matrix = blk.get("d") or []
        for r_idx, row_vals in enumerate(matrix):
            label = row_labels[r_idx] if r_idx < len(row_labels) else f"fila_{r_idx + 1}"
            vals = row_vals if isinstance(row_vals, list) else [row_vals]
            if has_named_subcols:
                for c_idx, val in enumerate(vals):
                    sub = sub_cols[c_idx] if c_idx < len(sub_cols) else f"col_{c_idx + 1}"
                    rows.append([gestion, label, sub, clean_cell(val)])
            else:
                val = vals[0] if vals else ""
                rows.append([gestion, label, clean_cell(val)])

    return headers, rows


def parse_md(path: Path) -> tuple[dict, str]:
    text = path.read_text(encoding="utf-8")
    if text.startswith("---\n"):
        parts = text.split("\n---\n", 1)
        if len(parts) == 2:
            return yaml.safe_load(parts[0][4:]) or {}, parts[1].lstrip("\n")
    return {}, text


def write_lf(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as f:
        f.write(content.replace("\r\n", "\n"))


def write_md(path: Path, fm: dict, body: str) -> None:
    content = (
        "---\n"
        + yaml.safe_dump(fm, allow_unicode=True, sort_keys=False, default_flow_style=False, width=100).strip()
        + "\n---\n\n"
        + body.replace("\r\n", "\n")
    )
    write_lf(path, content)


def extract_years_range(rows: list[list[str]], headers: list[str], title: str) -> tuple[str | None, str | None]:
    years: list[int] = []
    if headers and headers[0] == "gestion":
        for r in rows:
            for m in re.findall(r"\b(19\d{2}|20\d{2})\b", r[0]):
                years.append(int(m))
    if not years:
        for m in re.findall(r"\b(19\d{2}|20\d{2})\b", title):
            years.append(int(m))
    if not years:
        return None, None
    return f"{min(years)}-01-01", f"{max(years)}-12-31"


def cmd_index(args: argparse.Namespace) -> int:
    """Actualiza el índice maestro de los 615 cuadros de #/datos-estadisticos y reporta novedades."""
    cats = http_json("dato-abierto-categoria/anuario", {"id": args.anuario}, insecure=args.insecure)
    da_list = []
    for c in cats:
        items = http_json("dato-abierto/categoria", {"id": c["dac_id"], "anr_id": args.anuario}, insecure=args.insecure)
        da_list.extend(items)
    da_by_norm = {norm_title(x.get("dab_titulo", "")): x for x in da_list}

    cuadros = http_json("cuadro/indice", {}, insecure=args.insecure)
    last_upd = http_json("cuadro/last-update", {}, insecure=args.insecure)

    print(f"SIT API: {len(cuadros)} cuadros en #/datos-estadisticos, {len(da_list)} datasets en #/datos-abiertos (anuario {args.anuario}).")
    if isinstance(last_upd, list):
        print(f"Actualizaciones recientes reportadas por cuadro/last-update: {len(last_upd)}")
        for item in last_upd[:5]:
            if isinstance(item, dict):
                print(f"  - cdr_id={item.get('cdr_id')} | {item.get('cdr_titulo', '')[:70]} | {item.get('cdr_fecha_actualizacion', '')}")

    if args.dry_run:
        print("[dry-run] Sin cambios escritos en disco.")
        return 0

    out_csv = KNOWLEDGE_DIR / "classifications" / "cuadros-sit-indice.csv"
    with out_csv.open("w", encoding="utf-8", newline="\n") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["cdr_id", "cdr_capitulo", "cdr_orden", "cdr_titulo", "cdr_estado", "en_datos_abiertos", "dab_id", "portal_url"])
        for c in sorted(cuadros, key=lambda x: (int(x.get("cdr_capitulo", 0)), int(x.get("cdr_orden", 0)), int(x["cdr_id"]))):
            hit_da = da_by_norm.get(norm_title(c.get("cdr_titulo", "")))
            w.writerow([
                str(c["cdr_id"]),
                str(c.get("cdr_capitulo", "")),
                str(c.get("cdr_orden", "")),
                str(c.get("cdr_titulo", "")).strip(),
                str(c.get("cdr_estado", "")),
                "true" if hit_da else "false",
                str(hit_da["dab_id"]) if hit_da else "",
                f"https://sitservicios.lapaz.bo/portal-estadistico/#/service?id={c['cdr_id']}&o=c",
            ])

    md_path = KNOWLEDGE_DIR / "classifications" / "cuadros-sit-indice.md"
    fm, body = parse_md(md_path)
    new_sha = sha256_file(out_csv)
    for d in fm.get("x-odkn", {}).get("distributions", []):
        if d.get("path") == "/classifications/cuadros-sit-indice.csv":
            d["sha256"] = new_sha
    write_md(md_path, fm, body)
    print(f"Índice actualizado: {out_csv} (sha256={new_sha[:12]}...)")
    return 0


def cmd_sync_da(args: argparse.Namespace) -> int:
    """Sincroniza CSVs de #/datos-abiertos enlazados en .odkn/access/datasets/*.access.json."""
    access_files = sorted((KNOWLEDGE_DIR / ".odkn" / "access" / "datasets").glob("*.access.json"))
    targets = []
    for af in access_files:
        doc = json.loads(af.read_text(encoding="utf-8"))
        slug = af.name.replace(".access.json", "")
        for res in doc.get("resources", []):
            if res.get("access_kind") == "data-service" and str(res.get("resource_selector", "")).startswith("dato-abierto/"):
                dab_id = res["resource_selector"].split("/", 1)[1]
                if args.dab_id and str(args.dab_id) != dab_id:
                    continue
                targets.append((slug, dab_id))

    if not targets:
        print("No se encontraron datasets coincidentes en .odkn/access/datasets/.")
        return 1

    updated = 0
    for slug, dab_id in targets:
        csv_path = KNOWLEDGE_DIR / "nodes" / slug / "data.csv"
        old_sha = sha256_file(csv_path) if csv_path.exists() else ""
        if args.dry_run:
            print(f"[dry-run] Sincronizaría dab_id={dab_id} -> {csv_path.relative_to(REPO_ROOT)}")
            continue

        raw = http_bytes(f"dato-abierto/download/{dab_id}", insecure=args.insecure)
        text = raw.decode("utf-8-sig", errors="replace")
        reader = csv.reader(io.StringIO(text), delimiter=";")
        buf = io.StringIO()
        writer = csv.writer(buf, delimiter=",", lineterminator="\n")
        for row in reader:
            writer.writerow(row)
        csv_path.write_text(buf.getvalue(), encoding="utf-8", newline="\n")
        new_sha = sha256_file(csv_path)

        if new_sha != old_sha:
            md_path = KNOWLEDGE_DIR / "datasets" / f"{slug}.md"
            fm, body = parse_md(md_path)
            for d in fm.get("x-odkn", {}).get("distributions", []):
                if d.get("path") == f"/nodes/{slug}/data.csv":
                    d["sha256"] = new_sha
            write_md(md_path, fm, body)
            updated += 1
            print(f"[ACTUALIZADO] dab_id={dab_id} ({slug}): {old_sha[:8]} -> {new_sha[:8]}")
        else:
            print(f"[SIN CAMBIOS] dab_id={dab_id} ({slug})")

    print(f"Sincronización finalizada. Datasets modificados: {updated}/{len(targets)}.")
    return 0


def cmd_extract_cuadro(args: argparse.Namespace) -> int:
    """Extrae un cuadro de #/datos-estadisticos (GET cuadro/<cdr_id>) a CSV tidy + datapackage.yaml."""
    payload = http_json(f"cuadro/{args.cdr_id}", insecure=args.insecure)
    title = clean_cell(payload.get("cdr_titulo") or f"cuadro-{args.cdr_id}")
    headers, rows = parse_cdr_data(payload)
    cd = payload.get("cdr_data") or {}
    unit = clean_cell(cd.get("u") or "")
    source = clean_cell(cd.get("f") or "GAMLP - SIT")

    slug = slugify(f"cuadro-{args.cdr_id}-{title}")
    out_dir = Path(args.out_dir) if args.out_dir else (REPO_ROOT / "staging" / slug)
    out_dir.mkdir(parents=True, exist_ok=True)

    csv_path = out_dir / "data.csv"
    with csv_path.open("w", encoding="utf-8", newline="\n") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(headers)
        w.writerows(rows)

    dp = {
        "name": slug,
        "title": title,
        "description": f"Cuadro estadístico SIT cdr_id={args.cdr_id}. Unidad: {unit or 'N/D'}. Fuente: {source}.",
        "resources": [
            {
                "name": slug,
                "type": "table",
                "path": "./data.csv",
                "format": "csv",
                "mediatype": "text/csv",
                "encoding": "utf-8",
                "schema": {"fields": [{"name": h, "type": "string"} for h in headers]},
            }
        ],
    }
    write_lf(out_dir / "datapackage.yaml", yaml.safe_dump(dp, allow_unicode=True, sort_keys=False))
    print(f"Extraído cdr_id={args.cdr_id}: '{title}' ({len(rows)} filas, columnas={headers})")
    return 0


def cmd_build_bundle(args: argparse.Namespace) -> int:
    """Construye un bundle hermano ODKN v0.4 válido a partir de un conjunto de capítulos o slice de #/datos-estadisticos."""
    out_dir = Path(args.out_dir)
    chapters = {int(x.strip()) for x in args.chapters.split(",") if x.strip()}
    cuadros = http_json("cuadro/indice", {}, insecure=args.insecure)
    selected = [c for c in cuadros if int(c.get("cdr_capitulo", 0)) in chapters]
    selected.sort(key=lambda x: (int(x.get("cdr_capitulo", 0)), int(x.get("cdr_orden", 0)), int(x["cdr_id"])))

    if args.offset or args.limit:
        start = args.offset or 0
        end = start + args.limit if args.limit else None
        selected = selected[start:end]

    print(f"Construyendo bundle ODKN v0.4 en {out_dir} para {len(selected)} cuadros (capítulos={sorted(chapters)})...")

    now_iso = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    today = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")

    write_lf(out_dir / ".gitattributes", "* text=auto eol=lf\n")
    (out_dir / "datasets").mkdir(parents=True, exist_ok=True)
    (out_dir / "nodes").mkdir(parents=True, exist_ok=True)
    (out_dir / ".odkn" / "access" / "datasets").mkdir(parents=True, exist_ok=True)

    def fetch_one(c: dict):
        cid = int(c["cdr_id"])
        try:
            payload = http_json(f"cuadro/{cid}", insecure=args.insecure, timeout=30)
            return c, payload, None
        except Exception as exc:
            return c, None, str(exc)

    extracted = []
    skipped = []

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        results = list(pool.map(fetch_one, selected))

    cap_names = {
        1: "Capítulo 1: Aspectos Generales",
        2: "Capítulo 2: Información General",
        3: "Capítulo 3: Grandes Cifras",
        4: "Capítulo 4: Anexos",
    }
    by_cap: dict[int, list[tuple[str, str]]] = {}

    for c, payload, err in results:
        cid = int(c["cdr_id"])
        cap = int(c.get("cdr_capitulo", 0))
        if err or not isinstance(payload, dict):
            skipped.append((cid, err or "empty payload"))
            continue

        headers, rows = parse_cdr_data(payload)
        if not headers or not rows:
            skipped.append((cid, "empty cdr_data (posible cuadro estático .xlsx)"))
            continue

        cd = payload.get("cdr_data") or {}
        title = clean_cell(payload.get("cdr_titulo") or c.get("cdr_titulo") or f"Cuadro {cid}")
        th_list = cd.get("th") or []
        full_title = clean_cell(th_list[0].get("t")) if th_list and isinstance(th_list[0], dict) and th_list[0].get("t") else title
        unit = clean_cell(cd.get("u") or "")
        source = clean_cell(cd.get("f") or "GAMLP - SIT")
        notes = [clean_cell(n.get("n")) for n in (cd.get("tf") or []) if isinstance(n, dict) and n.get("n")]
        upd_at = str(payload.get("cdr_fecha_actualizacion") or "")

        slug = slugify(f"c{cid}-{title}")
        node_dir = out_dir / "nodes" / slug
        node_dir.mkdir(parents=True, exist_ok=True)

        csv_path = node_dir / "data.csv"
        with csv_path.open("w", encoding="utf-8", newline="\n") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(headers)
            w.writerows(rows)

        dp = {
            "name": slug,
            "title": title,
            "description": f"{full_title}. Unidad: {unit or 'N/D'}. Fuente: {source}.",
            "resources": [
                {
                    "name": slug,
                    "type": "table",
                    "path": "./data.csv",
                    "format": "csv",
                    "mediatype": "text/csv",
                    "encoding": "utf-8",
                    "schema": {"fields": [{"name": h, "type": "string"} for h in headers]},
                }
            ],
        }
        dp_path = node_dir / "datapackage.yaml"
        write_lf(dp_path, yaml.safe_dump(dp, allow_unicode=True, sort_keys=False))

        dp_sha = sha256_file(dp_path)
        csv_sha = sha256_file(csv_path)
        csv_bytes = csv_path.stat().st_size

        t_start, t_end = extract_years_range(rows, headers, full_title)
        x_odkn: dict = {
            "contracts": [
                {
                    "standard": "tableschema/datapackage",
                    "path": f"/nodes/{slug}/datapackage.yaml",
                    "sha256": dp_sha,
                }
            ],
            "distributions": [
                {
                    "path": f"/nodes/{slug}/data.csv",
                    "sha256": csv_sha,
                    "media_type": "text/csv",
                }
            ],
            "relations": [
                {"predicate": "dct:spatial", "ref": "https://www.wikidata.org/wiki/Q1491"},
            ],
        }
        if t_start and t_end:
            x_odkn["coverage"] = {"temporal": {"start": t_start, "end": t_end}}

        ds_fm = {
            "type": "Dataset",
            "title": title,
            "description": f"{full_title} ({unit}). Fuente: {source}." if unit else f"{full_title}. Fuente: {source}.",
            "resource": f"/nodes/{slug}/data.csv",
            "tags": ["lapaz", "gamlp", "sit", f"capitulo-{cap}", "TLP:CLEAR"],
            "sources": [
                {
                    "id": "contrato-dp",
                    "resource": f"/nodes/{slug}/datapackage.yaml",
                    "title": f"Contrato Frictionless Data Package de {title}",
                },
                {
                    "id": "sit-cuadro",
                    "resource": f"https://sitservicios.lapaz.bo/portal-estadistico/#/service?id={cid}&o=c",
                    "title": f"Portal Estadístico de La Paz - Cuadro cdr_id={cid}",
                },
            ],
            "generated": {"by": "antigravity/odkn-v0.4", "at": now_iso},
            "x-odkn": x_odkn,
        }

        body_lines = [
            f"# {title}",
            "",
            f"{full_title}.[^sit-cuadro]",
            "",
            "## Metadatos del Cuadro SIT",
            "",
            f"- **ID SIT (`cdr_id`):** `{cid}` ({cap_names.get(cap, f'Capítulo {cap}')})",
            f"- **Fuente institucional:** {source}",
            f"- **Unidad de medida:** {unit or 'No especificada'}",
            f"- **Última actualización SIT:** `{upd_at or 'N/D'}`",
            f"- **Registros extraídos:** {len(rows)} filas",
            f"- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/{slug}/datapackage.yaml) y [`data.csv`](../nodes/{slug}/data.csv).[^contrato-dp]",
            "",
        ]
        if notes:
            body_lines.append("## Notas Metodológicas del Cuadro")
            body_lines.append("")
            for n in notes:
                body_lines.append(f"- {n}")
            body_lines.append("")

        body_lines.extend([
            f"[^contrato-dp]: Contrato Frictionless Data Package (`nodes/{slug}/datapackage.yaml`).",
            f"[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id={cid}&o=c`, API `GET cuadro/{cid}`).",
        ])
        write_md(out_dir / "datasets" / f"{slug}.md", ds_fm, "\n".join(body_lines) + "\n")

        access_doc = {
            "schema_version": "0.4",
            "concept_id": f"datasets/{slug}",
            "resources": [
                {
                    "id": "local-csv",
                    "access_kind": "tabular-descriptor",
                    "distribution_ref": f"nodes/{slug}/data.csv",
                    "contract_ref": f"nodes/{slug}/datapackage.yaml",
                    "connector_id": "duckdb-tabular",
                    "max_bytes_hint": max(csv_bytes * 4, 65536),
                },
                {
                    "id": f"sit-cuadro-{cid}",
                    "access_kind": "data-service",
                    "endpoint_uri": f"{SIT_BASE}cuadro/{cid}",
                    "conforms_to": "https://sitservicios.lapaz.bo/portal-estadistico/",
                    "resource_selector": f"cuadro/{cid}",
                    "supported_formats": ["application/json"],
                    "contract_ref": f"nodes/{slug}/datapackage.yaml",
                    "max_bytes_hint": max(csv_bytes * 4, 1048576),
                    "read_only": True,
                    "connector_id": "sit-lapaz-rest",
                },
            ],
        }
        write_lf(
            out_dir / ".odkn" / "access" / "datasets" / f"{slug}.access.json",
            json.dumps(access_doc, ensure_ascii=False, indent=2) + "\n",
        )
        by_cap.setdefault(cap, []).append((f"[{cid}] {title}", slug))
        extracted.append(cid)

    # datasets/index.md (NO frontmatter!)
    ds_idx = [f"# Datasets — {args.title}\n"]
    for cap in sorted(by_cap.keys()):
        ds_idx.append(f"## {cap_names.get(cap, f'Capítulo {cap}')}\n")
        for label, slug in by_cap[cap]:
            ds_idx.append(f"* [{label}]({slug}.md)")
        ds_idx.append("")
    write_lf(out_dir / "datasets" / "index.md", "\n".join(ds_idx).rstrip() + "\n")

    # Root index.md
    root_fm = {
        "okf_version": "0.3",
        "title": args.title,
        "description": args.description or f"Bundle hermano ODKN v0.4 con {len(extracted)} cuadros extraídos de #/datos-estadisticos del Portal Estadístico de La Paz.",
        "license": "CC-BY-4.0",
        "x-odkn": {
            "base_uri": args.base_uri,
            "tlp_ceiling": "TLP:CLEAR",
            "prefixes": {
                "dct": "http://purl.org/dc/terms/",
                "dcat": "http://www.w3.org/ns/dcat#",
                "skos": "http://www.w3.org/2004/02/skos/core#",
                "lapaz": "https://datosbolivia.github.io/lapaz/knowledge/",
            },
            "type_map": {
                "Classification": "data",
                "Crosswalk": "data",
            },
        },
    }
    root_body = (
        f"# {args.title}\n\n"
        f"Bundle hermano ODKN v0.4 (OKF v0.3) del Catálogo de Datos Abiertos de La Paz con **{len(extracted)} cuadros estadísticos** "
        f"extraídos directamente desde la API REST del SIT (`GET cuadro/<cdr_id>`).\n\n"
        f"* [Datasets](datasets/index.md) - {len(extracted)} cuadros con contratos Frictionless (`datapackage.yaml`) y descriptores de acceso Capa 2.\n"
    )
    write_md(out_dir / "index.md", root_fm, root_body)

    # log.md
    log_text = (
        "# Bitácora del Bundle\n\n"
        f"## {today}\n"
        f"- Extracción inicial de {len(extracted)} cuadros estadísticos desde `#/datos-estadisticos` (capítulos {sorted(chapters)}; omitidos por `cdr_data` vacío: {len(skipped)}).\n"
    )
    write_lf(out_dir / "log.md", log_text)

    print(f"Completado: {len(extracted)} cuadros extraídos, {len(skipped)} omitidos.")
    if skipped:
        print("Omitidos (primeros 10):", skipped[:10])
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Pipeline ODKN para el Portal Estadístico de La Paz (SIT)")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_idx = sub.add_parser("index", help="Actualizar índice maestro de los 615 cuadros y ver cambios recientes")
    p_idx.add_argument("--anuario", type=int, default=ANUARIO_ABIERTO_DEFAULT)
    p_idx.add_argument("--dry-run", action="store_true")
    p_idx.add_argument("--insecure", action="store_true")
    p_idx.set_defaults(func=cmd_index)

    p_da = sub.add_parser("sync-datos-abiertos", help="Sincronizar CSVs de #/datos-abiertos enlazados en .odkn/access/")
    p_da.add_argument("--dab-id", type=str, default=None)
    p_da.add_argument("--all", action="store_true")
    p_da.add_argument("--dry-run", action="store_true")
    p_da.add_argument("--insecure", action="store_true")
    p_da.set_defaults(func=cmd_sync_da)

    p_ext = sub.add_parser("extract-cuadro", help="Extraer un cuadro de #/datos-estadisticos (cdr_id) a CSV tidy + datapackage.yaml")
    p_ext.add_argument("cdr_id", type=int)
    p_ext.add_argument("--out-dir", type=str, default=None)
    p_ext.add_argument("--insecure", action="store_true")
    p_ext.set_defaults(func=cmd_extract_cuadro)

    p_bnd = sub.add_parser("build-bundle", help="Construir un bundle hermano ODKN v0.4 para capítulos de #/datos-estadisticos")
    p_bnd.add_argument("--out-dir", required=True)
    p_bnd.add_argument("--title", required=True)
    p_bnd.add_argument("--description", default="")
    p_bnd.add_argument("--base-uri", required=True)
    p_bnd.add_argument("--chapters", required=True, help="Lista separada por comas, ej. 1,2,4")
    p_bnd.add_argument("--offset", type=int, default=0)
    p_bnd.add_argument("--limit", type=int, default=0)
    p_bnd.add_argument("--workers", type=int, default=8)
    p_bnd.add_argument("--insecure", action="store_true")
    p_bnd.set_defaults(func=cmd_build_bundle)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
