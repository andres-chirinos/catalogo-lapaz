---
type: Dataset
title: REGISTRO DE UNIONES LIBRES POR AÑO DE REGISTRO SEGÚN SEXO
description: 'MUNICPIO DE LA PAZ: REGISTRO DE UNIONES LIBRES POR AÑO DE REGISTRO SEGÚN SEXO, 2016 - 2022
  (p) ((En número)). Fuente: Dirección Nacional de Servicio de Registro Cívico - Departamento de Tecnologías
  y Registro Cívico (Elaborado con la Base de Datos de Registro Civil).'
resource: /nodes/c606-registro-de-uniones-libres-por-ano-de-registro-segun-sexo/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-4
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c606-registro-de-uniones-libres-por-ano-de-registro-segun-sexo/datapackage.yaml
  title: Contrato Frictionless Data Package de REGISTRO DE UNIONES LIBRES POR AÑO DE REGISTRO SEGÚN SEXO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=606&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=606
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c606-registro-de-uniones-libres-por-ano-de-registro-segun-sexo/datapackage.yaml
    sha256: a93db1c3b3361d0fad8d4cd80653c1c51ff8f882818a602eeb37932f23a36380
  distributions:
  - path: /nodes/c606-registro-de-uniones-libres-por-ano-de-registro-segun-sexo/data.csv
    sha256: 503f515cda7a5afa4d0de4f4fd7c6c0b2745212bcae4bb9d5ed702664560b46f
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2016-01-01'
      end: '2025-12-31'
---

# REGISTRO DE UNIONES LIBRES POR AÑO DE REGISTRO SEGÚN SEXO

MUNICPIO DE LA PAZ: REGISTRO DE UNIONES LIBRES POR AÑO DE REGISTRO SEGÚN SEXO, 2016 - 2022 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `606` (Capítulo 4: Anexos)
- **Fuente institucional:** Dirección Nacional de Servicio de Registro Cívico - Departamento de Tecnologías y Registro Cívico (Elaborado con la Base de Datos de Registro Civil)
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-11-17T15:21:14.783Z`
- **Registros extraídos:** 20 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c606-registro-de-uniones-libres-por-ano-de-registro-segun-sexo/datapackage.yaml) y [`data.csv`](../nodes/c606-registro-de-uniones-libres-por-ano-de-registro-segun-sexo/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c606-registro-de-uniones-libres-por-ano-de-registro-segun-sexo/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=606&o=c`, API `GET cuadro/606`).
