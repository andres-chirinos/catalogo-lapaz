# Catálogo de Datos Abiertos de La Paz — Bundle ODKN v0.4 (OKF v0.3)

Repositorio federado conforme al perfil **Open Data Knowledge Network (ODKN v0.4 sobre OKF v0.3)** (`andres-chirinos/odkn`) para los datos estadísticos abiertos del Gobierno Autónomo Municipal de La Paz (GAMLP) publicados en el [Portal Estadístico de La Paz](https://sitservicios.lapaz.bo/portal-estadistico/).

## Estructura del Bundle (`knowledge/`)

- `knowledge/index.md` — Manifiesto raíz OKF v0.3 / ODKN v0.4 (`tlp_ceiling: TLP:CLEAR`, `type_map: { Classification: data, Crosswalk: data }`).
- `knowledge/datasets/` — **63 datasets** (`type: Dataset`) con cobertura declarada, contratos Frictionless (`nodes/<slug>/datapackage.yaml`), hashes SHA-256 verificados y citas a fuentes primarias.
- `knowledge/classifications/` — Clasificaciones tabulares controladas:
  - `macrodistritos.md` / `macrodistritos.csv` (9 macrodistritos oficiales del Municipio de La Paz).
  - `cuadros-sit-indice.md` / `cuadros-sit-indice.csv` (**índice maestro de los 615 cuadros estadísticos** de `#/datos-estadisticos` cruzados con `#/datos-abiertos`).
- `knowledge/concepts/` — 9 conceptos de dominio municipal enlazados vía SKOS y Wikidata.
- `knowledge/services/` — Contrato OpenAPI 3.1 de la API REST del Portal Estadístico (`sit-portal-estadistico.openapi.yaml`).
- `knowledge/rules/` — Directrices metodológicas oficiales del GAMLP (Anexos 1–5).
- `knowledge/.odkn/access/` — Descriptores de acceso Capa 2 (`schema_version: "0.4"`), conectando 59 datasets directamente a los endpoints vivos `dato-abierto/download/<dab_id>` del SIT.
- `knowledge/.odkn/drift/` — Perfiles observados locales y *heartbeat* (`_run.json`) generados por `odkn profile`.

## Bundles Hermanos ODKN v0.4 (`bundles/` — `#/datos-estadisticos`)

Para respetar el límite de empaquetado de ODKN (**50 MiB / 2,000 archivos** por bundle), los **573 cuadros** con datos JSON extraídos de `#/datos-estadisticos` se organizan en 3 bundles hermanos validados de forma independiente:

- `bundles/sit-general-y-anexos/` — **79 cuadros** (Capítulos 1, 2 y 4: Aspectos Generales, Información General y Anexos).
- `bundles/sit-grandes-cifras-parte-1/` — **240 cuadros** (Capítulo 3: Grandes Cifras, parte 1).
- `bundles/sit-grandes-cifras-parte-2/` — **254 cuadros** (Capítulo 3: Grandes Cifras, parte 2).

## Mantenibilidad y Sincronización (`scripts/sync_sit_lapaz.py`)

La SPA Angular del portal consume endpoints REST JSON/CSV en `https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/`.

```bash
# 1. Consultar cambios recientes (cuadro/last-update) y refrescar el índice de los 615 cuadros
python3 scripts/sync_sit_lapaz.py index --insecure

# 2. Sincronizar datasets enlazados de #/datos-abiertos (recalcula sha256 sin tocar verified[])
python3 scripts/sync_sit_lapaz.py sync-datos-abiertos --all --insecure

# 3. Extraer cualquier cuadro de #/datos-estadisticos (ej. cdr_id=215) a CSV tidy + datapackage.yaml
python3 scripts/sync_sit_lapaz.py extract-cuadro 215 --insecure
```

*(Nota: `--insecure` permite operar cuando el servidor del SIT omite un certificado intermedio en su cadena TLS.)*

## Instalación, Validación y Empaquetado ODKN

```bash
# Instalar el CLI oficial de ODKN desde PyPI
pip install odkn
# o usando requirements.txt
pip install -r requirements.txt

# Perfilar distribuciones locales en .odkn/drift/
odkn profile knowledge

# Validar conformancia ODKN en todos los bundles (debe retornar [])
for b in knowledge bundles/sit-general-y-anexos bundles/sit-grandes-cifras-parte-1 bundles/sit-grandes-cifras-parte-2; do
  odkn validate "$b" --json
done

# Empaquetar release offline determinístico
odkn pack knowledge -o catalogo-lapaz-odkn.tar.gz
```

La validación automática de los 4 bundles y su empaquetado `odkn pack` se ejecuta en CI mediante [`.github/workflows/odkn-validate.yml`](.github/workflows/odkn-validate.yml).
