---
type: Dataset
title: NACIMIENTOS INSCRITOS SEGÚN SEXO
description: 'MUNICIPIO DE LA PAZ: NACIMIENTOS INSCRITOS SEGÚN SEXO, 2010 - 2021 (p) ((En número)). Fuente:
  Dirección Nacional de Servicio de Registro Cívico - Departamento de Tecnologías y Registro Cívico.'
resource: /nodes/c269-nacimientos-inscritos-segun-sexo/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c269-nacimientos-inscritos-segun-sexo/datapackage.yaml
  title: Contrato Frictionless Data Package de NACIMIENTOS INSCRITOS SEGÚN SEXO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=269&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=269
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c269-nacimientos-inscritos-segun-sexo/datapackage.yaml
    sha256: 49fd878298d141eeeba73cfb5c78f20ecbf88fb8d87bb5d2e10d18cbc96509c1
  distributions:
  - path: /nodes/c269-nacimientos-inscritos-segun-sexo/data.csv
    sha256: 3b4a666b3fe055c2a7e3cb66a90ef6631ea9bb0a512db1a805f702ee7a92ee0f
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# NACIMIENTOS INSCRITOS SEGÚN SEXO

MUNICIPIO DE LA PAZ: NACIMIENTOS INSCRITOS SEGÚN SEXO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `269` (Capítulo 2: Información General)
- **Fuente institucional:** Dirección Nacional de Servicio de Registro Cívico - Departamento de Tecnologías y Registro Cívico
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-29T14:15:45.450Z`
- **Registros extraídos:** 48 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c269-nacimientos-inscritos-segun-sexo/datapackage.yaml) y [`data.csv`](../nodes/c269-nacimientos-inscritos-segun-sexo/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Corresponde a una omisión involuntaria a cargo de la Notaría

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c269-nacimientos-inscritos-segun-sexo/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=269&o=c`, API `GET cuadro/269`).
