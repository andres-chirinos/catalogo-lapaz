---
type: Dataset
title: BASE EMPRESARIAL VIGENTE POR GESTIÓN SEGÚN DEPARTAMENTO
description: 'BOLIVIA: BASE EMPRESARIAL VIGENTE POR GESTIÓN SEGÚN DEPARTAMENTO, 2014 - 2022 (p) ((En cantidad
  de empresas y porcentaje)). Fuente: Servicio Plurinacional de Registro de Comercio.'
resource: /nodes/c339-base-empresarial-vigente-por-gestion-segun-departamento/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c339-base-empresarial-vigente-por-gestion-segun-departamento/datapackage.yaml
  title: Contrato Frictionless Data Package de BASE EMPRESARIAL VIGENTE POR GESTIÓN SEGÚN DEPARTAMENTO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=339&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=339
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c339-base-empresarial-vigente-por-gestion-segun-departamento/datapackage.yaml
    sha256: 5679aa658d8184543ea55cfb4ed3106e00ee7583fcd6576ce13430088daaa024
  distributions:
  - path: /nodes/c339-base-empresarial-vigente-por-gestion-segun-departamento/data.csv
    sha256: 96278e903e3f49b7f8aeb928411b327858692c45068e8d128bc9f74c3a6ac5a5
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# BASE EMPRESARIAL VIGENTE POR GESTIÓN SEGÚN DEPARTAMENTO

BOLIVIA: BASE EMPRESARIAL VIGENTE POR GESTIÓN SEGÚN DEPARTAMENTO, 2014 - 2022 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `339` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Servicio Plurinacional de Registro de Comercio
- **Unidad de medida:** (En cantidad de empresas y porcentaje)
- **Última actualización SIT:** `2026-11-13T16:32:07.897Z`
- **Registros extraídos:** 144 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c339-base-empresarial-vigente-por-gestion-segun-departamento/datapackage.yaml) y [`data.csv`](../nodes/c339-base-empresarial-vigente-por-gestion-segun-departamento/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c339-base-empresarial-vigente-por-gestion-segun-departamento/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=339&o=c`, API `GET cuadro/339`).
