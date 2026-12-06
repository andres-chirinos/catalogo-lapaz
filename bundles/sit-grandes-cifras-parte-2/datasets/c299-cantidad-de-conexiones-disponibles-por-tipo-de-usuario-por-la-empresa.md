---
type: Dataset
title: CANTIDAD DE CONEXIONES DISPONIBLES POR TIPO DE USUARIO, POR LA EMPRESA "DELAPAZ"
description: 'DEPARTAMENTO DE LA PAZ: CANTIDAD DE CONEXIONES DISPONIBLES POR TIPO DE USUARIO, POR LA EMPRESA
  "DELAPAZ", 2010 - 2021 (p) ((En número de conexiones)). Fuente: Distribuidora de Electricidad La Paz
  S.A..'
resource: /nodes/c299-cantidad-de-conexiones-disponibles-por-tipo-de-usuario-por-la-empresa/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c299-cantidad-de-conexiones-disponibles-por-tipo-de-usuario-por-la-empresa/datapackage.yaml
  title: Contrato Frictionless Data Package de CANTIDAD DE CONEXIONES DISPONIBLES POR TIPO DE USUARIO,
    POR LA EMPRESA "DELAPAZ"
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=299&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=299
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c299-cantidad-de-conexiones-disponibles-por-tipo-de-usuario-por-la-empresa/datapackage.yaml
    sha256: 2472a07847b94eae17c7f08f8e1cb60165e0e69a0ed00b462256bae375bf9cdb
  distributions:
  - path: /nodes/c299-cantidad-de-conexiones-disponibles-por-tipo-de-usuario-por-la-empresa/data.csv
    sha256: 4c652b69f68848130338920bde0d0a2418ae4711792f93e8f5dbb72879883798
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CANTIDAD DE CONEXIONES DISPONIBLES POR TIPO DE USUARIO, POR LA EMPRESA "DELAPAZ"

DEPARTAMENTO DE LA PAZ: CANTIDAD DE CONEXIONES DISPONIBLES POR TIPO DE USUARIO, POR LA EMPRESA "DELAPAZ", 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `299` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Distribuidora de Electricidad La Paz S.A.
- **Unidad de medida:** (En número de conexiones)
- **Última actualización SIT:** `2026-11-12T21:32:33.555Z`
- **Registros extraídos:** 112 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c299-cantidad-de-conexiones-disponibles-por-tipo-de-usuario-por-la-empresa/datapackage.yaml) y [`data.csv`](../nodes/c299-cantidad-de-conexiones-disponibles-por-tipo-de-usuario-por-la-empresa/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: A partir de la gestión 2021, fueron modificadas las categorías por tipo de usuario de acuerdo a la información remitida por DELAPAZ
- DELAPAZ: Distribuidora de Electricidad La Paz S.A.

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c299-cantidad-de-conexiones-disponibles-por-tipo-de-usuario-por-la-empresa/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=299&o=c`, API `GET cuadro/299`).
