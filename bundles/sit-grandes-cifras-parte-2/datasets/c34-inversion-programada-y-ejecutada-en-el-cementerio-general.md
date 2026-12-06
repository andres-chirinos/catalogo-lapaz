---
type: Dataset
title: INVERSIÓN PROGRAMADA Y EJECUTADA EN EL CEMENTERIO GENERAL
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN EL CEMENTERIO
  GENERAL, 2010 - 2021 (p) ((En bolivianos)). Fuente: Entidad Descentralizada Municipal de Cementerios
  de La Paz.'
resource: /nodes/c34-inversion-programada-y-ejecutada-en-el-cementerio-general/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c34-inversion-programada-y-ejecutada-en-el-cementerio-general/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN PROGRAMADA Y EJECUTADA EN EL CEMENTERIO GENERAL
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=34&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=34
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c34-inversion-programada-y-ejecutada-en-el-cementerio-general/datapackage.yaml
    sha256: f22c3911445f2c62a448343f372029525a1b3d55718e55cafbd6a1430bee6bf5
  distributions:
  - path: /nodes/c34-inversion-programada-y-ejecutada-en-el-cementerio-general/data.csv
    sha256: 5b1af33c571d9de41fba893529dab970534414b7200304af06d003f57d85be34
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INVERSIÓN PROGRAMADA Y EJECUTADA EN EL CEMENTERIO GENERAL

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN EL CEMENTERIO GENERAL, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `34` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Entidad Descentralizada Municipal de Cementerios de La Paz
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-09-14T19:13:35.037Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c34-inversion-programada-y-ejecutada-en-el-cementerio-general/datapackage.yaml) y [`data.csv`](../nodes/c34-inversion-programada-y-ejecutada-en-el-cementerio-general/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c34-inversion-programada-y-ejecutada-en-el-cementerio-general/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=34&o=c`, API `GET cuadro/34`).
