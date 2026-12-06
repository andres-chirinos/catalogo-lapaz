---
type: Dataset
title: INVERSIÓN PROGRAMADA Y EJECUTADA EN PUENTES VEHICULARES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN PUENTES VEHICULARES,
  2010 - 2021 (p) ((En bolivianos)). Fuente: Secretaría Municipal de Planificación - Dirección de Investigación,
  Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal.'
resource: /nodes/c300-inversion-programada-y-ejecutada-en-puentes-vehiculares/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c300-inversion-programada-y-ejecutada-en-puentes-vehiculares/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN PROGRAMADA Y EJECUTADA EN PUENTES VEHICULARES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=300&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=300
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c300-inversion-programada-y-ejecutada-en-puentes-vehiculares/datapackage.yaml
    sha256: f206d9891df4e64232402fdbed4a7c1f04caa417b9ca0a9743be291e6e64f657
  distributions:
  - path: /nodes/c300-inversion-programada-y-ejecutada-en-puentes-vehiculares/data.csv
    sha256: 0aaa958429647d7933b838bb6db72a129c57692631421bb5e1e2bef155c77dbd
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INVERSIÓN PROGRAMADA Y EJECUTADA EN PUENTES VEHICULARES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN PUENTES VEHICULARES, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `300` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-11-12T19:19:04.399Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c300-inversion-programada-y-ejecutada-en-puentes-vehiculares/datapackage.yaml) y [`data.csv`](../nodes/c300-inversion-programada-y-ejecutada-en-puentes-vehiculares/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Para el cálculo 2012 - 2015, se toma en cuenta el Área de Línea Base "Puentes"

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c300-inversion-programada-y-ejecutada-en-puentes-vehiculares/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=300&o=c`, API `GET cuadro/300`).
