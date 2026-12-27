---
type: Dataset
title: PERSONAS MAYORES DE 18 AÑOS QUE SUFRIERON ALGÚN TIPO DE VIOLENCIA FÍSICA, PSICOLÓGICA O ECONÓMICA
  EN LOS ÚLTIMOS 12 MESES POR MACRODISTRITO SEGÚN SEXO
description: 'PERSONAS MAYORES DE 18 AÑOS QUE SUFRIERON ALGÚN TIPO DE VIOLENCIA FÍSICA, PSICOLÓGICA O
  ECONÓMICA EN LOS ÚLTIMOS 12 MESES POR MACRODISTRITO SEGÚN SEXO ((En porcentaje)). Fuente: Secretaría
  Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Encuesta
  Municipal de Hogares 2018 y 2023.'
resource: /nodes/c287-personas-mayores-de-18-anos-que-sufrieron-algun-tipo-de-violencia-fisi/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c287-personas-mayores-de-18-anos-que-sufrieron-algun-tipo-de-violencia-fisi/datapackage.yaml
  title: Contrato Frictionless Data Package de PERSONAS MAYORES DE 18 AÑOS QUE SUFRIERON ALGÚN TIPO DE
    VIOLENCIA FÍSICA, PSICOLÓGICA O ECONÓMICA EN LOS ÚLTIMOS 12 MESES POR MACRODISTRITO SEGÚN SEXO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=287&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=287
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c287-personas-mayores-de-18-anos-que-sufrieron-algun-tipo-de-violencia-fisi/datapackage.yaml
    sha256: aed488f017ed629a095fbc20785fd526c9d10c550405fb31c7ab8cf7fe825ba8
  distributions:
  - path: /nodes/c287-personas-mayores-de-18-anos-que-sufrieron-algun-tipo-de-violencia-fisi/data.csv
    sha256: 1e878380ae4c61f335e0457de70c38edd5fa4aa83a2efcaa5c191619ec8345e1
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2018-01-01'
      end: '2023-12-31'
---

# PERSONAS MAYORES DE 18 AÑOS QUE SUFRIERON ALGÚN TIPO DE VIOLENCIA FÍSICA, PSICOLÓGICA O ECONÓMICA EN LOS ÚLTIMOS 12 MESES POR MACRODISTRITO SEGÚN SEXO

PERSONAS MAYORES DE 18 AÑOS QUE SUFRIERON ALGÚN TIPO DE VIOLENCIA FÍSICA, PSICOLÓGICA O ECONÓMICA EN LOS ÚLTIMOS 12 MESES POR MACRODISTRITO SEGÚN SEXO.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `287` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Encuesta Municipal de Hogares 2018 y 2023
- **Unidad de medida:** (En porcentaje)
- **Última actualización SIT:** `2026-11-11T23:54:16.685Z`
- **Registros extraídos:** 20 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c287-personas-mayores-de-18-anos-que-sufrieron-algun-tipo-de-violencia-fisi/datapackage.yaml) y [`data.csv`](../nodes/c287-personas-mayores-de-18-anos-que-sufrieron-algun-tipo-de-violencia-fisi/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c287-personas-mayores-de-18-anos-que-sufrieron-algun-tipo-de-violencia-fisi/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=287&o=c`, API `GET cuadro/287`).
