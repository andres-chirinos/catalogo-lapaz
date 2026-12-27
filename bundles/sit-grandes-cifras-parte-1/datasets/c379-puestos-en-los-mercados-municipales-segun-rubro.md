---
type: Dataset
title: PUESTOS EN LOS MERCADOS MUNICIPALES SEGÚN RUBRO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PUESTOS EN LOS MERCADOS MUNICIPALES SEGÚN RUBRO,
  2010 - 2022 (p) ((En número de puestos )). Fuente: Secretaría Municipal de Desarrollo Económico - Dirección
  de Actividades Económicas y Mercados.'
resource: /nodes/c379-puestos-en-los-mercados-municipales-segun-rubro/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c379-puestos-en-los-mercados-municipales-segun-rubro/datapackage.yaml
  title: Contrato Frictionless Data Package de PUESTOS EN LOS MERCADOS MUNICIPALES SEGÚN RUBRO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=379&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=379
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c379-puestos-en-los-mercados-municipales-segun-rubro/datapackage.yaml
    sha256: 77ee5cf2aa2f7de769079b8d0e521be7f3efc8d8e82e3a805082944f694911db
  distributions:
  - path: /nodes/c379-puestos-en-los-mercados-municipales-segun-rubro/data.csv
    sha256: e9d724c788a16cd024310b1058190de6a0a97169cb59cbb3fb9cb1032649b11c
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PUESTOS EN LOS MERCADOS MUNICIPALES SEGÚN RUBRO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PUESTOS EN LOS MERCADOS MUNICIPALES SEGÚN RUBRO, 2010 - 2022 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `379` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Económico - Dirección de Actividades Económicas y Mercados
- **Unidad de medida:** (En número de puestos )
- **Última actualización SIT:** `2026-09-08T20:58:23.171Z`
- **Registros extraídos:** 160 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c379-puestos-en-los-mercados-municipales-segun-rubro/datapackage.yaml) y [`data.csv`](../nodes/c379-puestos-en-los-mercados-municipales-segun-rubro/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) En la gestión 2010 se realizaron varias bajas en registros de puestos, esto debido a la recuperación de puestos de venta sin uso en los mercados del municipio de La Paz

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c379-puestos-en-los-mercados-municipales-segun-rubro/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=379&o=c`, API `GET cuadro/379`).
