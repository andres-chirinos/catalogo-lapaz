---
type: Dataset
title: MONTO DE LAS PRINCIPALES INVERSIONES EN INFRAESTRUCTURA POR UNIDAD EDUCATIVA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: MONTO DE LAS PRINCIPALES INVERSIONES EN INFRAESTRUCTURA
  POR UNIDAD EDUCATIVA , 2010 - 2021 (p) ((En bolivianos)). Fuente: Secretaría Municipal de Planificación
  - Dirección de Investigación, Información y Estadísticas Municipales - Línea Base Histórica de Inversión
  Municipal.'
resource: /nodes/c312-monto-de-las-principales-inversiones-en-infraestructura-por-unidad-edu/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c312-monto-de-las-principales-inversiones-en-infraestructura-por-unidad-edu/datapackage.yaml
  title: Contrato Frictionless Data Package de MONTO DE LAS PRINCIPALES INVERSIONES EN INFRAESTRUCTURA
    POR UNIDAD EDUCATIVA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=312&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=312
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c312-monto-de-las-principales-inversiones-en-infraestructura-por-unidad-edu/datapackage.yaml
    sha256: 9c395b5e53a0501daafe5aa08fd3393c2e75c1b6ca6706b22baacccf3840f766
  distributions:
  - path: /nodes/c312-monto-de-las-principales-inversiones-en-infraestructura-por-unidad-edu/data.csv
    sha256: 3f0f9df5f60c3451460b688ee419734d1363f0c228e182aabf7068abc1d9f6a3
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2021-12-31'
---

# MONTO DE LAS PRINCIPALES INVERSIONES EN INFRAESTRUCTURA POR UNIDAD EDUCATIVA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: MONTO DE LAS PRINCIPALES INVERSIONES EN INFRAESTRUCTURA POR UNIDAD EDUCATIVA , 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `312` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2025-07-14T16:06:49.966Z`
- **Registros extraídos:** 53 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c312-monto-de-las-principales-inversiones-en-infraestructura-por-unidad-edu/datapackage.yaml) y [`data.csv`](../nodes/c312-monto-de-las-principales-inversiones-en-infraestructura-por-unidad-edu/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Hasta el año 2022 se consideran las inversiones que superan los Bs. 500.000, a partir del año 2023 se consideran las intervenciones mayores a Bs. 200.000.
- (1) Unidades Educativas con inversiones que tienen continuidad por más de una gestión
- UE: Unidad Educativa
- CRP: Centro de Recursos Pedagógicos

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c312-monto-de-las-principales-inversiones-en-infraestructura-por-unidad-edu/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=312&o=c`, API `GET cuadro/312`).
