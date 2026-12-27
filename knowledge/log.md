# Bitácora de Cambios de Conocimiento y Datos

## 2026-12-06
- Migración integral del bundle a **ODKN v0.4 sobre OKF v0.3**: añadido `okf_version: "0.3"`, `.gitattributes` (LF), `x-odkn` con `tlp_ceiling: TLP:CLEAR` y `type_map: { Classification: data, Crosswalk: data }`.
- Reorganización de 63 conceptos `type: Dataset` en `datasets/<slug>.md` (eliminando `nodes/<slug>/index.md` para cumplir OKF `E004`) y limpieza de contratos Frictionless en `nodes/<slug>/datapackage.yaml` con `sha256` verificados.
- Creación de descriptores de acceso Capa 2 (`.odkn/access/datasets/*.access.json`, `schema_version: "0.4"`), enlazando 59 datasets directamente a los endpoints vivos `dato-abierto/download/<dab_id>` del SIT.
- Incorporación de `classifications/macrodistritos.md` (9 macrodistritos oficiales), `classifications/cuadros-sit-indice.md` (inventario completo de los 615 cuadros de `#/datos-estadisticos`), `services/sit-portal-estadistico.md` (contrato OpenAPI 3.1) y `rules/directrices-estadisticas-gamlp.md`.
- Creación del pipeline de sincronización y monitoreo de drift `scripts/sync_sit_lapaz.py`.

## 2026-10-30
- Desduplicación integral de las series municipales: consolidación de 179 registros a 60 datasets canónicos (última versión disponible por código municipal SIT).
- Eliminación de snapshots históricos redundantes (años 2022 y 2023 sustituidos por la última entrega consolidada).
- Ubicación de recursos de datos junto a sus contratos sintácticos: normalización de 60 archivos CSV en UTF-8 dentro de cada nodo soberano (`knowledge/nodes/<slug>/data.csv`).
- Actualización de contratos Frictionless (`datapackage.yaml`) y fichas OKF v0.2 referenciando ruta relativa `./data.csv` y enlace de custodia en Kaggle.
- Ingesta de 3 nuevos datasets procedentes de Datatón La Paz 2026 Punto Cero: `infraestructuras-educativas-municipales-2024`, `diagnostico-servicios-y-equipamiento-unidades-educativas` (D5 Educación Urbana) y `ciudadania-digital-autenticaciones-por-sistema-y-ano` (D1 Base Digital / AGETIC).
- Normalización sintáctica completa de 63 contratos `datapackage.yaml` y fichas de conocimiento `index.md`.
