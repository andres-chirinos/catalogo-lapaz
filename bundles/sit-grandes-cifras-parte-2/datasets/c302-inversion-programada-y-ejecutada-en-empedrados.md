---
type: Dataset
title: INVERSIÓN PROGRAMADA Y EJECUTADA EN EMPEDRADOS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN EMPEDRADOS, 2010
  - 2021 (p) ((En bolivianos)). Fuente: Secretaría Municipal de Planificación - Dirección de Investigación,
  Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal.'
resource: /nodes/c302-inversion-programada-y-ejecutada-en-empedrados/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c302-inversion-programada-y-ejecutada-en-empedrados/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN PROGRAMADA Y EJECUTADA EN EMPEDRADOS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=302&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=302
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c302-inversion-programada-y-ejecutada-en-empedrados/datapackage.yaml
    sha256: 99d774b784e7453afcc01ba20e0bef484dd03819cb5c475c1eff599d56570727
  distributions:
  - path: /nodes/c302-inversion-programada-y-ejecutada-en-empedrados/data.csv
    sha256: bc4919148222228a9cd6ecb952b2bf7eba20c8f31d84f3d234c4ab5d4abfa9da
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INVERSIÓN PROGRAMADA Y EJECUTADA EN EMPEDRADOS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN EMPEDRADOS, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `302` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-11-12T19:23:58.297Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c302-inversion-programada-y-ejecutada-en-empedrados/datapackage.yaml) y [`data.csv`](../nodes/c302-inversion-programada-y-ejecutada-en-empedrados/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Para la gestión 2018 se ha considerado la ejecución presupuestaria de aquellas obras donde exclusivamente se han realizado empedrados; no se han considerado las obras donde adicionalmente indican la ejecución de: obras complementarias u obras civiles, muros, cunetas, aceras, otros
- (2) Para la gestión 2019 se ha considerado la ejecución presupuestaria de aquellas obras donde se han realizado empedrados, junto con obras complementarias u obras civiles, muros, cunetas, aceras, otros

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c302-inversion-programada-y-ejecutada-en-empedrados/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=302&o=c`, API `GET cuadro/302`).
