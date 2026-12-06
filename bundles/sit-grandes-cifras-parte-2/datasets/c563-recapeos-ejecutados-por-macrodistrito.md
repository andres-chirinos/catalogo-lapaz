---
type: Dataset
title: RECAPEOS EJECUTADOS POR MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RECAPEOS EJECUTADOS POR MACRODISTRITO, 2012 - 2021
  (p) ((En metros cuadrados)). Fuente: Empresa Municipal de Asfaltos y Vías.'
resource: /nodes/c563-recapeos-ejecutados-por-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c563-recapeos-ejecutados-por-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de RECAPEOS EJECUTADOS POR MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=563&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=563
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c563-recapeos-ejecutados-por-macrodistrito/datapackage.yaml
    sha256: a6d789cf270a8cba25aa181482b773588c0d100791c7cad8332e25a1d0a1298b
  distributions:
  - path: /nodes/c563-recapeos-ejecutados-por-macrodistrito/data.csv
    sha256: 1dde0e5422094d250127d1645149fe689d3626aaa1315531d2072197b9cc0122
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2012-01-01'
      end: '2025-12-31'
---

# RECAPEOS EJECUTADOS POR MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RECAPEOS EJECUTADOS POR MACRODISTRITO, 2012 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `563` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Empresa Municipal de Asfaltos y Vías
- **Unidad de medida:** (En metros cuadrados)
- **Última actualización SIT:** `2026-09-03T19:12:01.723Z`
- **Registros extraídos:** 112 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c563-recapeos-ejecutados-por-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c563-recapeos-ejecutados-por-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: La presente certificación corresponde a la información detallada en la gestión 2025, en el entendido que la información anterior a la mencionada gestión, fue validada con certificaciones, informes y con las autoridades correspondientes, en su momento dado
- (1) Refiere a aquellas intervenciones que corresponden a las áreas que se encuentran entre dos o más macrodistritos
- n.a.: No aplica

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c563-recapeos-ejecutados-por-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=563&o=c`, API `GET cuadro/563`).
