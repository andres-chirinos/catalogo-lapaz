---
type: Dataset
title: INVERSIÓN PROGRAMADA Y EJECUTADA EN SERVICIOS HIGIÉNICOS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN SERVICIOS HIGIÉNICOS,
  2010 - 2021 (p) ((En bolivianos)). Fuente: Secretaría Ejecutiva Municipal - Dirección de Actividades
  Económicas, Promoción de Inversiones y Turismo.'
resource: /nodes/c28-inversion-programada-y-ejecutada-en-servicios-higienicos/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c28-inversion-programada-y-ejecutada-en-servicios-higienicos/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN PROGRAMADA Y EJECUTADA EN SERVICIOS HIGIÉNICOS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=28&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=28
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c28-inversion-programada-y-ejecutada-en-servicios-higienicos/datapackage.yaml
    sha256: 0d186cf0f8e44eb351a24dfacea8d19d1f8c1396e9b7349ce6cb0184949c28a0
  distributions:
  - path: /nodes/c28-inversion-programada-y-ejecutada-en-servicios-higienicos/data.csv
    sha256: 32b6c4d23661c7303e60eecb4ab9b21f7b3d5c5827415be0d39325a55d452a84
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INVERSIÓN PROGRAMADA Y EJECUTADA EN SERVICIOS HIGIÉNICOS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN SERVICIOS HIGIÉNICOS, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `28` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Ejecutiva Municipal - Dirección de Actividades Económicas, Promoción de Inversiones y Turismo
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-10-21T21:46:28.085Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c28-inversion-programada-y-ejecutada-en-servicios-higienicos/datapackage.yaml) y [`data.csv`](../nodes/c28-inversion-programada-y-ejecutada-en-servicios-higienicos/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c28-inversion-programada-y-ejecutada-en-servicios-higienicos/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=28&o=c`, API `GET cuadro/28`).
