---
type: Dataset
title: INVERSIÓN PROGRAMADA Y EJECUTADA EN INFRAESTRUCTURA Y PROMOCIÓN DE LA ACTIVIDAD DEPORTIVA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN INFRAESTRUCTURA
  Y PROMOCIÓN DE LA ACTIVIDAD DEPORTIVA, 2010 - 2021 (p) ((En bolivianos)). Fuente: Secretaría Municipal
  de Desarrollo Humano - Dirección de Salud y Deportes.'
resource: /nodes/c158-inversion-programada-y-ejecutada-en-infraestructura-y-promocion-de-la/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c158-inversion-programada-y-ejecutada-en-infraestructura-y-promocion-de-la/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN PROGRAMADA Y EJECUTADA EN INFRAESTRUCTURA Y PROMOCIÓN
    DE LA ACTIVIDAD DEPORTIVA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=158&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=158
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c158-inversion-programada-y-ejecutada-en-infraestructura-y-promocion-de-la/datapackage.yaml
    sha256: 54143f27735cf98b7ebfbc8076f84a2c2aa414149fa14c6882fbd45162b04636
  distributions:
  - path: /nodes/c158-inversion-programada-y-ejecutada-en-infraestructura-y-promocion-de-la/data.csv
    sha256: 29be785d6cdb97bd1b8b605af6749ed54d1d823ca61b801219ebc050681b0f7c
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INVERSIÓN PROGRAMADA Y EJECUTADA EN INFRAESTRUCTURA Y PROMOCIÓN DE LA ACTIVIDAD DEPORTIVA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN INFRAESTRUCTURA Y PROMOCIÓN DE LA ACTIVIDAD DEPORTIVA, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `158` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-05-21T16:55:18.272Z`
- **Registros extraídos:** 64 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c158-inversion-programada-y-ejecutada-en-infraestructura-y-promocion-de-la/datapackage.yaml) y [`data.csv`](../nodes/c158-inversion-programada-y-ejecutada-en-infraestructura-y-promocion-de-la/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c158-inversion-programada-y-ejecutada-en-infraestructura-y-promocion-de-la/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=158&o=c`, API `GET cuadro/158`).
