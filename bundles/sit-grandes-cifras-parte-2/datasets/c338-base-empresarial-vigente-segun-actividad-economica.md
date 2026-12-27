---
type: Dataset
title: BASE EMPRESARIAL VIGENTE SEGÚN ACTIVIDAD ECONÓMICA
description: 'DEPARTAMENTO DE LA PAZ: BASE EMPRESARIAL VIGENTE SEGÚN ACTIVIDAD ECONÓMICA, GESTIÓN 2010
  - 2021 (p) ((En cantidad de empresas)). Fuente: Servicio Plurinacional de Registro de Comercio.'
resource: /nodes/c338-base-empresarial-vigente-segun-actividad-economica/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c338-base-empresarial-vigente-segun-actividad-economica/datapackage.yaml
  title: Contrato Frictionless Data Package de BASE EMPRESARIAL VIGENTE SEGÚN ACTIVIDAD ECONÓMICA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=338&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=338
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c338-base-empresarial-vigente-segun-actividad-economica/datapackage.yaml
    sha256: 494b07ebee83aa017803110473e587608ce4879063a18624160c2797d323216e
  distributions:
  - path: /nodes/c338-base-empresarial-vigente-segun-actividad-economica/data.csv
    sha256: 99057e35996cb1fc3734e25a1eb935b3b6dd52b12e6112170b8b964a5341461f
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# BASE EMPRESARIAL VIGENTE SEGÚN ACTIVIDAD ECONÓMICA

DEPARTAMENTO DE LA PAZ: BASE EMPRESARIAL VIGENTE SEGÚN ACTIVIDAD ECONÓMICA, GESTIÓN 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `338` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Servicio Plurinacional de Registro de Comercio
- **Unidad de medida:** (En cantidad de empresas)
- **Última actualización SIT:** `2026-11-12T23:51:59.341Z`
- **Registros extraídos:** 336 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c338-base-empresarial-vigente-segun-actividad-economica/datapackage.yaml) y [`data.csv`](../nodes/c338-base-empresarial-vigente-segun-actividad-economica/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c338-base-empresarial-vigente-segun-actividad-economica/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=338&o=c`, API `GET cuadro/338`).
