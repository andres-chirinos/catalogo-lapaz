---
type: Dataset
title: CANTIDAD DE EMPRESAS CANCELADAS SEGÚN TIPO SOCIETARIO
description: 'MUNICIPIO DE LA PAZ: CANTIDAD DE EMPRESAS CANCELADAS SEGÚN TIPO SOCIETARIO, 2010 - 2021
  (p) ((En cantidad de empresas)). Fuente: Servicio Plurinacional de Registro de Comercio.'
resource: /nodes/c342-cantidad-de-empresas-canceladas-segun-tipo-societario/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c342-cantidad-de-empresas-canceladas-segun-tipo-societario/datapackage.yaml
  title: Contrato Frictionless Data Package de CANTIDAD DE EMPRESAS CANCELADAS SEGÚN TIPO SOCIETARIO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=342&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=342
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c342-cantidad-de-empresas-canceladas-segun-tipo-societario/datapackage.yaml
    sha256: 3bd07c5e927b5781d48f39c1d2d9b4fc9abf0580077bdfaec123ae013bfe2a9c
  distributions:
  - path: /nodes/c342-cantidad-de-empresas-canceladas-segun-tipo-societario/data.csv
    sha256: 34228df2c3ae9e7f2a29b1d9916673869a1fd65e763106289cbca22eb1c9fd7a
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CANTIDAD DE EMPRESAS CANCELADAS SEGÚN TIPO SOCIETARIO

MUNICIPIO DE LA PAZ: CANTIDAD DE EMPRESAS CANCELADAS SEGÚN TIPO SOCIETARIO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `342` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Servicio Plurinacional de Registro de Comercio
- **Unidad de medida:** (En cantidad de empresas)
- **Última actualización SIT:** `2026-11-12T23:58:37.379Z`
- **Registros extraídos:** 96 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c342-cantidad-de-empresas-canceladas-segun-tipo-societario/datapackage.yaml) y [`data.csv`](../nodes/c342-cantidad-de-empresas-canceladas-segun-tipo-societario/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c342-cantidad-de-empresas-canceladas-segun-tipo-societario/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=342&o=c`, API `GET cuadro/342`).
