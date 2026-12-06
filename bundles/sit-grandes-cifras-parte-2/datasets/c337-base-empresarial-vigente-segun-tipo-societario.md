---
type: Dataset
title: BASE EMPRESARIAL VIGENTE SEGÚN TIPO SOCIETARIO
description: 'DEPARTAMENTO DE LA PAZ: BASE EMPRESARIAL VIGENTE SEGÚN TIPO SOCIETARIO, GESTIÓN 2010 - 2021
  (p) ((En cantidad de empresas)). Fuente: Servicio Plurinacional de Registro de Comercio.'
resource: /nodes/c337-base-empresarial-vigente-segun-tipo-societario/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c337-base-empresarial-vigente-segun-tipo-societario/datapackage.yaml
  title: Contrato Frictionless Data Package de BASE EMPRESARIAL VIGENTE SEGÚN TIPO SOCIETARIO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=337&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=337
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c337-base-empresarial-vigente-segun-tipo-societario/datapackage.yaml
    sha256: 7f974d89d5d01c0faad70d1f42ede0baef79fb8955572b2206fdb9a455e734d0
  distributions:
  - path: /nodes/c337-base-empresarial-vigente-segun-tipo-societario/data.csv
    sha256: a30f9b57d194a61e44c024c7c641ab9dbfbce0c4670ba5b1e823a2476f9ee458
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# BASE EMPRESARIAL VIGENTE SEGÚN TIPO SOCIETARIO

DEPARTAMENTO DE LA PAZ: BASE EMPRESARIAL VIGENTE SEGÚN TIPO SOCIETARIO, GESTIÓN 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `337` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Servicio Plurinacional de Registro de Comercio
- **Unidad de medida:** (En cantidad de empresas)
- **Última actualización SIT:** `2026-11-12T23:52:05.077Z`
- **Registros extraídos:** 144 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c337-base-empresarial-vigente-segun-tipo-societario/datapackage.yaml) y [`data.csv`](../nodes/c337-base-empresarial-vigente-segun-tipo-societario/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c337-base-empresarial-vigente-segun-tipo-societario/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=337&o=c`, API `GET cuadro/337`).
