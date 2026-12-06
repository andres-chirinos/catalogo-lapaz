---
type: Dataset
title: ACCIONES EJECUTADAS EN EL PROGRAMA DE ZONAS SEGURAS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ACCIONES EJECUTADAS EN EL PROGRAMA DE ZONAS SEGURAS,
  2010 - 2022 (p) ((Descripción de actividades)). Fuente: Secretaría Municipal de Movilidad y Seguridad
  Ciudadana - Dirección de Seguridad Ciudadana.'
resource: /nodes/c463-acciones-ejecutadas-en-el-programa-de-zonas-seguras/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c463-acciones-ejecutadas-en-el-programa-de-zonas-seguras/datapackage.yaml
  title: Contrato Frictionless Data Package de ACCIONES EJECUTADAS EN EL PROGRAMA DE ZONAS SEGURAS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=463&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=463
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c463-acciones-ejecutadas-en-el-programa-de-zonas-seguras/datapackage.yaml
    sha256: 46ed9094badb81820dafe68bf31f3ffdfffba3c3de64a875850dd660b7ffe17a
  distributions:
  - path: /nodes/c463-acciones-ejecutadas-en-el-programa-de-zonas-seguras/data.csv
    sha256: ed3e26b3f2865a9cbfeaaebda9d70d7a19534caa4c848f0c5c96f2ab64552147
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2022-12-31'
---

# ACCIONES EJECUTADAS EN EL PROGRAMA DE ZONAS SEGURAS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ACCIONES EJECUTADAS EN EL PROGRAMA DE ZONAS SEGURAS, 2010 - 2022 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `463` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Movilidad y Seguridad Ciudadana - Dirección de Seguridad Ciudadana
- **Unidad de medida:** (Descripción de actividades)
- **Última actualización SIT:** `2026-04-29T18:46:20.157Z`
- **Registros extraídos:** 16 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c463-acciones-ejecutadas-en-el-programa-de-zonas-seguras/datapackage.yaml) y [`data.csv`](../nodes/c463-acciones-ejecutadas-en-el-programa-de-zonas-seguras/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Gestion 2025: Se pone en conocimiento que, en el perímetro del Macrodistrito Max Paredes, la intervención se realizó en el distrito “14 de Septiembre Callampaya, hacia una zona segura” y no así en Villa Fátima; por lo que se solicita amablemente realizar la corrección de dicho dato, ya que no es posible editarlo.

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c463-acciones-ejecutadas-en-el-programa-de-zonas-seguras/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=463&o=c`, API `GET cuadro/463`).
