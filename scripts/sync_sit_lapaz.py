#!/usr/bin/env python3
"""Pipeline mantenible de sincronización y monitoreo de drift para el Portal Estadístico de La Paz (SIT).

Uso:
  python3 scripts/sync_sit_lapaz.py index [--dry-run] [--insecure]
  python3 scripts/sync_sit_lapaz.py sync-datos-abiertos [--dab-id ID | --all] [--dry-run] [--insecure]
  python3 scripts/sync_sit_lapaz.py extract-cuadro <cdr_id> [--out-dir DIR] [--insecure]
"""

from __future__ import annotations

import argparse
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


def http_json(path: str, payload: dict | None = None, *, insecure: bool = False, timeout: int = 30):
    url = SIT_BASE + path.lstrip("/")
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    headers = {"Content-Type": "application/json"} if payload is not None else {}
    req = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(req, context=make_ssl_context(insecure), timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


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


def slugify(s: str, max_len: int = 80) -> str:
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s[:max_len].rstrip("-")


def parse_md(path: Path) -> tuple[dict, str]:
    text = path.read_text(encoding="utf-8")
    if text.startswith("---\n"):
        parts = text.split("\n---\n", 1)
        if len(parts) == 2:
            return yaml.safe_load(parts[0][4:]) or {}, parts[1].lstrip("\n")
    return {}, text


def write_md(path: Path, fm: dict, body: str) -> None:
    content = (
        "---\n"
        + yaml.safe_dump(fm, allow_unicode=True, sort_keys=False, default_flow_style=False, width=100).strip()
        + "\n---\n\n"
        + body.replace("\r\n", "\n")
    )
    with path.open("w", encoding="utf-8", newline="\n") as f:
        f.write(content)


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

    # Update sha256 in classifications/cuadros-sit-indice.md without touching verified[]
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
        # Normalize semicolon-delimited SIT CSV to standard comma-delimited UTF-8 LF CSV
        reader = csv.reader(io.StringIO(text), delimiter=";")
        buf = io.StringIO()
        writer = csv.writer(buf, delimiter=",", lineterminator="\n")
        for row in reader:
            writer.writerow(row)
        normalized = buf.getvalue()
        csv_path.write_text(normalized, encoding="utf-8", newline="\n")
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
    print("Sugerencia: ejecute `odkn profile knowledge && odkn validate knowledge --json` para actualizar .odkn/drift/.")
    return 0


def cmd_extract_cuadro(args: argparse.Namespace) -> int:
    """Extrae un cuadro de #/datos-estadisticos (GET cuadro/<cdr_id>) a CSV tidy + datapackage.yaml."""
    payload = http_json(f"cuadro/{args.cdr_id}", insecure=args.insecure)
    title = str(payload.get("cdr_titulo") or f"cuadro-{args.cdr_id}").strip()
    cdr_data = payload.get("cdr_data") or {}
    years_blocks = cdr_data.get("a") or []
    row_labels = cdr_data.get("l") or cdr_data.get("lb") or []
    unit = str(cdr_data.get("u") or "").strip()
    source = str(cdr_data.get("f") or "GAMLP - SIT").strip()

    # Flatten row labels if nested
    flat_labels: list[str] = []
    if isinstance(row_labels, list):
        for item in row_labels:
            if isinstance(item, dict):
                flat_labels.append(str(item.get("n") or item.get("label") or item.get("t") or item))
            elif isinstance(item, list):
                flat_labels.append(" / ".join(str(x) for x in item if x))
            else:
                flat_labels.append(str(item))

    rows: list[tuple[str, str, str]] = []
    for blk in years_blocks:
        if not isinstance(blk, dict):
            continue
        gestion = str(blk.get("g") or "").strip()
        matrix = blk.get("d") or []
        for idx, cell in enumerate(matrix):
            label = flat_labels[idx] if idx < len(flat_labels) else f"fila_{idx + 1}"
            val = cell[0] if isinstance(cell, list) and cell else cell
            rows.append((gestion, label, "" if val is None else str(val).strip()))

    slug = slugify(f"cuadro-{args.cdr_id}-{title}")
    out_dir = Path(args.out_dir) if args.out_dir else (REPO_ROOT / "staging" / slug)
    out_dir.mkdir(parents=True, exist_ok=True)

    csv_path = out_dir / "data.csv"
    with csv_path.open("w", encoding="utf-8", newline="\n") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["gestion", "categoria", "valor"])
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
                "schema": {
                    "fields": [
                        {"name": "gestion", "type": "string", "description": "Año o periodo reportado"},
                        {"name": "categoria", "type": "string", "description": "Desagregación o fila del cuadro"},
                        {"name": "valor", "type": "string", "description": f"Valor reportado ({unit})" if unit else "Valor reportado"},
                    ]
                },
            }
        ],
    }
    dp_path = out_dir / "datapackage.yaml"
    dp_path.write_text(yaml.safe_dump(dp, allow_unicode=True, sort_keys=False), encoding="utf-8", newline="\n")

    print(f"Extraído cdr_id={args.cdr_id}: '{title}'")
    print(f"  Actualización SIT: {payload.get('cdr_fecha_actualizacion')}")
    print(f"  Filas tidy generadas: {len(rows)}")
    print(f"  Archivos: {csv_path} y {dp_path}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Pipeline ODKN para el Portal Estadístico de La Paz (SIT)")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_idx = sub.add_parser("index", help="Actualizar índice maestro de los 615 cuadros y ver cambios recientes")
    p_idx.add_argument("--anuario", type=int, default=ANUARIO_ABIERTO_DEFAULT)
    p_idx.add_argument("--dry-run", action="store_true")
    p_idx.add_argument("--insecure", action="store_true", help="Omitir verificación TLS si el servidor SIT omite cadena intermedia")
    p_idx.set_defaults(func=cmd_index)

    p_da = sub.add_parser("sync-datos-abiertos", help="Sincronizar CSVs de #/datos-abiertos enlazados en .odkn/access/")
    p_da.add_argument("--dab-id", type=str, default=None, help="Sincronizar solo un dab_id específico")
    p_da.add_argument("--all", action="store_true", help="Sincronizar todos los datasets enlazados")
    p_da.add_argument("--dry-run", action="store_true")
    p_da.add_argument("--insecure", action="store_true")
    p_da.set_defaults(func=cmd_sync_da)

    p_ext = sub.add_parser("extract-cuadro", help="Extraer un cuadro de #/datos-estadisticos (cdr_id) a CSV tidy + datapackage.yaml")
    p_ext.add_argument("cdr_id", type=int)
    p_ext.add_argument("--out-dir", type=str, default=None)
    p_ext.add_argument("--insecure", action="store_true")
    p_ext.set_defaults(func=cmd_extract_cuadro)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
