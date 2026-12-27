---
type: Dataset
title: SECTORES DEL MERCADO DE TRABAJO DE LA POBLACIÓN OCUPADA POR MACRODISTRITO Y DISTRITO, 2012
description: 'MUNICIPIO DE LA PAZ: SECTORES DEL MERCADO DE TRABAJO DE LA POBLACIÓN OCUPADA POR MACRODISTRITO
  Y DISTRITO, 2012 ((En porcentajes y número de personas)). Fuente: Secretaría Municipal de Planificación
  - Dirección de Investigación, Información y Estadísticas Municipales - Programa de Análisis e Investigación
  Municipal - Encuesta Municipal de Empleo, 2012.'
resource: /nodes/c234-sectores-del-mercado-de-trabajo-de-la-poblacion-ocupada-por-macrodistr/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c234-sectores-del-mercado-de-trabajo-de-la-poblacion-ocupada-por-macrodistr/datapackage.yaml
  title: Contrato Frictionless Data Package de SECTORES DEL MERCADO DE TRABAJO DE LA POBLACIÓN OCUPADA
    POR MACRODISTRITO Y DISTRITO, 2012
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=234&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=234
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c234-sectores-del-mercado-de-trabajo-de-la-poblacion-ocupada-por-macrodistr/datapackage.yaml
    sha256: 580d9f294658088b13391c502d66f33d24e829124756a0609acc20ef348cd39b
  distributions:
  - path: /nodes/c234-sectores-del-mercado-de-trabajo-de-la-poblacion-ocupada-por-macrodistr/data.csv
    sha256: afd9444def81b6c180facffdca11e88793f3852574d8242f5643a079f0f0fc98
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2012-01-01'
      end: '2012-12-31'
---

# SECTORES DEL MERCADO DE TRABAJO DE LA POBLACIÓN OCUPADA POR MACRODISTRITO Y DISTRITO, 2012

MUNICIPIO DE LA PAZ: SECTORES DEL MERCADO DE TRABAJO DE LA POBLACIÓN OCUPADA POR MACRODISTRITO Y DISTRITO, 2012.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `234` (Capítulo 2: Información General)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Programa de Análisis e Investigación Municipal - Encuesta Municipal de Empleo, 2012
- **Unidad de medida:** (En porcentajes y número de personas)
- **Última actualización SIT:** `2023-03-23T14:13:26.491Z`
- **Registros extraídos:** 33 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c234-sectores-del-mercado-de-trabajo-de-la-poblacion-ocupada-por-macrodistr/datapackage.yaml) y [`data.csv`](../nodes/c234-sectores-del-mercado-de-trabajo-de-la-poblacion-ocupada-por-macrodistr/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c234-sectores-del-mercado-de-trabajo-de-la-poblacion-ocupada-por-macrodistr/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=234&o=c`, API `GET cuadro/234`).
