---
type: Dataset
title: INVERSIÓN PROGRAMADA Y EJECUTADA EN MEJORAMIENTO VIAL
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN MEJORAMIENTO
  VIAL, 2010 - 2021 (p) ((En bolivianos)). Fuente: Secretaría Municipal de Planificación - Dirección de
  Investigación, Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal.'
resource: /nodes/c304-inversion-programada-y-ejecutada-en-mejoramiento-vial/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c304-inversion-programada-y-ejecutada-en-mejoramiento-vial/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN PROGRAMADA Y EJECUTADA EN MEJORAMIENTO VIAL
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=304&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=304
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c304-inversion-programada-y-ejecutada-en-mejoramiento-vial/datapackage.yaml
    sha256: c6a831b2d445b1d82f6daea8877f9c5749ae65bb17eb159b127112298bc8c098
  distributions:
  - path: /nodes/c304-inversion-programada-y-ejecutada-en-mejoramiento-vial/data.csv
    sha256: effb26f2f8a59fe028ed4a184c773a6c19e2417694e47d99fd08e984b231d47f
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INVERSIÓN PROGRAMADA Y EJECUTADA EN MEJORAMIENTO VIAL

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN MEJORAMIENTO VIAL, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `304` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-11-12T19:28:33.094Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c304-inversion-programada-y-ejecutada-en-mejoramiento-vial/datapackage.yaml) y [`data.csv`](../nodes/c304-inversion-programada-y-ejecutada-en-mejoramiento-vial/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c304-inversion-programada-y-ejecutada-en-mejoramiento-vial/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=304&o=c`, API `GET cuadro/304`).
