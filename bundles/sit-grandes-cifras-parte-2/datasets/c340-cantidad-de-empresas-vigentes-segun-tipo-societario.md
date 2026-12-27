---
type: Dataset
title: CANTIDAD DE EMPRESAS VIGENTES SEGÚN TIPO SOCIETARIO
description: 'MUNICIPIO DE LA PAZ: CANTIDAD DE EMPRESAS VIGENTES SEGÚN TIPO SOCIETARIO, 2010 - 2021 (p)
  ((En cantidad de empresas)). Fuente: Servicio Plurinacional de Registro de Comercio.'
resource: /nodes/c340-cantidad-de-empresas-vigentes-segun-tipo-societario/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c340-cantidad-de-empresas-vigentes-segun-tipo-societario/datapackage.yaml
  title: Contrato Frictionless Data Package de CANTIDAD DE EMPRESAS VIGENTES SEGÚN TIPO SOCIETARIO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=340&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=340
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c340-cantidad-de-empresas-vigentes-segun-tipo-societario/datapackage.yaml
    sha256: f2f1febdc5092cfdff6ca35aaff8f1f0232c0fdf3554c6383c8da49942cf9a64
  distributions:
  - path: /nodes/c340-cantidad-de-empresas-vigentes-segun-tipo-societario/data.csv
    sha256: ddcb1ea53477a0a30946b37f3fa56112d76fbde32eac06989649299d0b7a1db3
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CANTIDAD DE EMPRESAS VIGENTES SEGÚN TIPO SOCIETARIO

MUNICIPIO DE LA PAZ: CANTIDAD DE EMPRESAS VIGENTES SEGÚN TIPO SOCIETARIO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `340` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Servicio Plurinacional de Registro de Comercio
- **Unidad de medida:** (En cantidad de empresas)
- **Última actualización SIT:** `2026-11-17T15:00:44.797Z`
- **Registros extraídos:** 160 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c340-cantidad-de-empresas-vigentes-segun-tipo-societario/datapackage.yaml) y [`data.csv`](../nodes/c340-cantidad-de-empresas-vigentes-segun-tipo-societario/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c340-cantidad-de-empresas-vigentes-segun-tipo-societario/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=340&o=c`, API `GET cuadro/340`).
