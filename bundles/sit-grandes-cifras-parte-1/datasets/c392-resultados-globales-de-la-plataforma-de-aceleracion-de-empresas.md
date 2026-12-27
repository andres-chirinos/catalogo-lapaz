---
type: Dataset
title: RESULTADOS GLOBALES DE LA PLATAFORMA DE ACELERACIÓN DE EMPRESAS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RESULTADOS GLOBALES DE LA PLATAFORMA DE ACELERACIÓN
  DE EMPRESAS 2010 - 2021 (p) ((En número de beneficiarios)). Fuente: Secretaría Ejecutiva Municipal -
  Dirección de Actividades Económicas, Promoción de Inversiones y Turismo.'
resource: /nodes/c392-resultados-globales-de-la-plataforma-de-aceleracion-de-empresas/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c392-resultados-globales-de-la-plataforma-de-aceleracion-de-empresas/datapackage.yaml
  title: Contrato Frictionless Data Package de RESULTADOS GLOBALES DE LA PLATAFORMA DE ACELERACIÓN DE
    EMPRESAS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=392&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=392
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c392-resultados-globales-de-la-plataforma-de-aceleracion-de-empresas/datapackage.yaml
    sha256: aa49ad9aa491c9a01aa3c4881ffdab132cf7bc6b61c8a5107e40d5e9a57cc979
  distributions:
  - path: /nodes/c392-resultados-globales-de-la-plataforma-de-aceleracion-de-empresas/data.csv
    sha256: 5b2a60607894893de70401d02d12e5127e9b68706475f9a06de38cd15e169609
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# RESULTADOS GLOBALES DE LA PLATAFORMA DE ACELERACIÓN DE EMPRESAS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RESULTADOS GLOBALES DE LA PLATAFORMA DE ACELERACIÓN DE EMPRESAS 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `392` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Ejecutiva Municipal - Dirección de Actividades Económicas, Promoción de Inversiones y Turismo
- **Unidad de medida:** (En número de beneficiarios)
- **Última actualización SIT:** `2026-09-07T19:56:54.221Z`
- **Registros extraídos:** 64 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c392-resultados-globales-de-la-plataforma-de-aceleracion-de-empresas/datapackage.yaml) y [`data.csv`](../nodes/c392-resultados-globales-de-la-plataforma-de-aceleracion-de-empresas/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c392-resultados-globales-de-la-plataforma-de-aceleracion-de-empresas/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=392&o=c`, API `GET cuadro/392`).
