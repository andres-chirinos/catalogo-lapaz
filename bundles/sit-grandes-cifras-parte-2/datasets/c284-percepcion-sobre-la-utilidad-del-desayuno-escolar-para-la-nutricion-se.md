---
type: Dataset
title: PERCEPCIÓN SOBRE LA UTILIDAD DEL DESAYUNO ESCOLAR PARA LA NUTRICIÓN, SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PERCEPCIÓN SOBRE LA UTILIDAD DEL DESAYUNO ESCOLAR
  PARA LA NUTRICIÓN, SEGÚN MACRODISTRITO, 2011, 2012, 2014 y 2016 ((En porcentaje)). Fuente: Secretaría
  Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Encuesta
  Municipal SISMA 2011, 2012, 2014 y 2016.'
resource: /nodes/c284-percepcion-sobre-la-utilidad-del-desayuno-escolar-para-la-nutricion-se/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c284-percepcion-sobre-la-utilidad-del-desayuno-escolar-para-la-nutricion-se/datapackage.yaml
  title: Contrato Frictionless Data Package de PERCEPCIÓN SOBRE LA UTILIDAD DEL DESAYUNO ESCOLAR PARA
    LA NUTRICIÓN, SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=284&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=284
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c284-percepcion-sobre-la-utilidad-del-desayuno-escolar-para-la-nutricion-se/datapackage.yaml
    sha256: 2ec30b05939af0e3325cdfe1968503eebda929eb19d9966d6803f434c41f7f06
  distributions:
  - path: /nodes/c284-percepcion-sobre-la-utilidad-del-desayuno-escolar-para-la-nutricion-se/data.csv
    sha256: 30e13fa9f705f431778c5d0ffa502bbc676ad6bc23bac6b351a875130f682e6e
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2011-01-01'
      end: '2016-12-31'
---

# PERCEPCIÓN SOBRE LA UTILIDAD DEL DESAYUNO ESCOLAR PARA LA NUTRICIÓN, SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PERCEPCIÓN SOBRE LA UTILIDAD DEL DESAYUNO ESCOLAR PARA LA NUTRICIÓN, SEGÚN MACRODISTRITO, 2011, 2012, 2014 y 2016.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `284` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Encuesta Municipal SISMA 2011, 2012, 2014 y 2016
- **Unidad de medida:** (En porcentaje)
- **Última actualización SIT:** `2023-07-11T21:01:19.030Z`
- **Registros extraídos:** 40 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c284-percepcion-sobre-la-utilidad-del-desayuno-escolar-para-la-nutricion-se/datapackage.yaml) y [`data.csv`](../nodes/c284-percepcion-sobre-la-utilidad-del-desayuno-escolar-para-la-nutricion-se/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: El cuadro fue elaborado en base a la Encuesta Municipal SISMA. Se recopiló la información con la pregunta: ¿Considera que el desayuno escolar es para la nutrición de sus hijos...?
- SISMA: Sistema de Monitoreo y Ajuste

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c284-percepcion-sobre-la-utilidad-del-desayuno-escolar-para-la-nutricion-se/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=284&o=c`, API `GET cuadro/284`).
