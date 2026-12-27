---
type: Dataset
title: PARQUE AUTOMOTOR AGRUPADO POR CLASE (1)
description: 'MUNICIPIO DE LA PAZ: PARQUE AUTOMOTOR AGRUPADO POR CLASE (1), 2010 - 2021 (p) ((En número
  de vehículos)). Fuente: Administración Tributaria Municipal.'
resource: /nodes/c275-parque-automotor-agrupado-por-clase-1/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c275-parque-automotor-agrupado-por-clase-1/datapackage.yaml
  title: Contrato Frictionless Data Package de PARQUE AUTOMOTOR AGRUPADO POR CLASE (1)
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=275&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=275
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c275-parque-automotor-agrupado-por-clase-1/datapackage.yaml
    sha256: 2aa3f6c42d6d2878fc4d7121e64805bd409e5986e8b921a2a8ce14b85d0f2b5f
  distributions:
  - path: /nodes/c275-parque-automotor-agrupado-por-clase-1/data.csv
    sha256: dcc9b72fa827c25b12636c29fff4142fb861b5aa449104f1e5922fb924e64fd5
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PARQUE AUTOMOTOR AGRUPADO POR CLASE (1)

MUNICIPIO DE LA PAZ: PARQUE AUTOMOTOR AGRUPADO POR CLASE (1), 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `275` (Capítulo 2: Información General)
- **Fuente institucional:** Administración Tributaria Municipal
- **Unidad de medida:** (En número de vehículos)
- **Última actualización SIT:** `2026-09-21T15:55:17.932Z`
- **Registros extraídos:** 256 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c275-parque-automotor-agrupado-por-clase-1/datapackage.yaml) y [`data.csv`](../nodes/c275-parque-automotor-agrupado-por-clase-1/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: La información fue extraída del Registro Único para la Administración Tributaria Municipal
- (1) Vehículos reemplacados con radicatoria definida

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c275-parque-automotor-agrupado-por-clase-1/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=275&o=c`, API `GET cuadro/275`).
