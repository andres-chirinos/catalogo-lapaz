---
type: Dataset
title: INVERSIÓN EN CONSTRUCCIÓN EN UNIDADES EDUCATIVAS INTERVENIDAS CON OBRAS DE CONSTRUCCIÓN SEGÚN MACRODISTRITO
description: 'INVERSIÓN EN CONSTRUCCIÓN EN UNIDADES EDUCATIVAS INTERVENIDAS CON OBRAS DE CONSTRUCCIÓN
  SEGÚN MACRODISTRITO ((En bolivianos)). Fuente: Secretaría Municipal de Planificación - Dirección de
  Investigación, Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal.'
resource: /nodes/c310-inversion-en-construccion-en-unidades-educativas-intervenidas-con-obra/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c310-inversion-en-construccion-en-unidades-educativas-intervenidas-con-obra/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN EN CONSTRUCCIÓN EN UNIDADES EDUCATIVAS INTERVENIDAS
    CON OBRAS DE CONSTRUCCIÓN SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=310&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=310
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c310-inversion-en-construccion-en-unidades-educativas-intervenidas-con-obra/datapackage.yaml
    sha256: f579d3f411f4142362a6c4fa35e2fef60aebb82d80cee78d2005f21ada12df09
  distributions:
  - path: /nodes/c310-inversion-en-construccion-en-unidades-educativas-intervenidas-con-obra/data.csv
    sha256: 337377604754590daf2b9167cf3d6f071ff03f9da95e1afeef770206097f1b55
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INVERSIÓN EN CONSTRUCCIÓN EN UNIDADES EDUCATIVAS INTERVENIDAS CON OBRAS DE CONSTRUCCIÓN SEGÚN MACRODISTRITO

INVERSIÓN EN CONSTRUCCIÓN EN UNIDADES EDUCATIVAS INTERVENIDAS CON OBRAS DE CONSTRUCCIÓN SEGÚN MACRODISTRITO.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `310` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-11-12T19:58:30.168Z`
- **Registros extraídos:** 480 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c310-inversion-en-construccion-en-unidades-educativas-intervenidas-con-obra/datapackage.yaml) y [`data.csv`](../nodes/c310-inversion-en-construccion-en-unidades-educativas-intervenidas-con-obra/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c310-inversion-en-construccion-en-unidades-educativas-intervenidas-con-obra/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=310&o=c`, API `GET cuadro/310`).
