---
type: Dataset
title: CANTIDAD DE EMPRESAS INSCRITAS SEGÚN TIPO SOCIETARIO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CANTIDAD DE EMPRESAS INSCRITAS SEGÚN TIPO SOCIETARIO,
  2010,2011,2012,2013,2014,2015,2016,2017,2018,2019,2020,2021,NaN,2022 (p) ((En cantidad de empresas)).
  Fuente: Servicio Plurinacional de Registro de Comercio.'
resource: /nodes/c341-cantidad-de-empresas-inscritas-segun-tipo-societario/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c341-cantidad-de-empresas-inscritas-segun-tipo-societario/datapackage.yaml
  title: Contrato Frictionless Data Package de CANTIDAD DE EMPRESAS INSCRITAS SEGÚN TIPO SOCIETARIO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=341&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=341
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c341-cantidad-de-empresas-inscritas-segun-tipo-societario/datapackage.yaml
    sha256: ef43d222c450e08942a666577180f2e4369fa6e3ad30c501904362b358d51c63
  distributions:
  - path: /nodes/c341-cantidad-de-empresas-inscritas-segun-tipo-societario/data.csv
    sha256: ffc0221317facf2211d54450cd3e70944044349f06fa8fb03e66c01b9f945bcf
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CANTIDAD DE EMPRESAS INSCRITAS SEGÚN TIPO SOCIETARIO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CANTIDAD DE EMPRESAS INSCRITAS SEGÚN TIPO SOCIETARIO, 2010,2011,2012,2013,2014,2015,2016,2017,2018,2019,2020,2021,NaN,2022 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `341` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Servicio Plurinacional de Registro de Comercio
- **Unidad de medida:** (En cantidad de empresas)
- **Última actualización SIT:** `2026-11-12T23:57:51.990Z`
- **Registros extraídos:** 128 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c341-cantidad-de-empresas-inscritas-segun-tipo-societario/datapackage.yaml) y [`data.csv`](../nodes/c341-cantidad-de-empresas-inscritas-segun-tipo-societario/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c341-cantidad-de-empresas-inscritas-segun-tipo-societario/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=341&o=c`, API `GET cuadro/341`).
