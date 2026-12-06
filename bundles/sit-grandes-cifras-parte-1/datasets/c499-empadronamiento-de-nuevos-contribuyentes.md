---
type: Dataset
title: EMPADRONAMIENTO DE NUEVOS CONTRIBUYENTES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: EMPADRONAMIENTO DE NUEVOS CONTRIBUYENTES, 2010 -
  2021 (p) ((En número)). Fuente: Administración Tributaria Municipal.'
resource: /nodes/c499-empadronamiento-de-nuevos-contribuyentes/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c499-empadronamiento-de-nuevos-contribuyentes/datapackage.yaml
  title: Contrato Frictionless Data Package de EMPADRONAMIENTO DE NUEVOS CONTRIBUYENTES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=499&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=499
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c499-empadronamiento-de-nuevos-contribuyentes/datapackage.yaml
    sha256: d564050c41351c29c73cc674b4ca88629dbf874da364a337c54288529b39808e
  distributions:
  - path: /nodes/c499-empadronamiento-de-nuevos-contribuyentes/data.csv
    sha256: d5b814088dc95826f4a4215c2285f785b9c081873dce1cd98d8827d1812e4f58
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# EMPADRONAMIENTO DE NUEVOS CONTRIBUYENTES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: EMPADRONAMIENTO DE NUEVOS CONTRIBUYENTES, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `499` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Administración Tributaria Municipal
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-21T15:56:41.918Z`
- **Registros extraídos:** 48 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c499-empadronamiento-de-nuevos-contribuyentes/datapackage.yaml) y [`data.csv`](../nodes/c499-empadronamiento-de-nuevos-contribuyentes/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Los empadronamientos de la gestión 2016 tienen una alza debido a que una inmobiliaria empadronó las propiedades que oferta
- Nota 2: El comportamiento en la gestión 2017 se dio por el reempadronamiento que ejecutó la Unidad de Actividades Económicas, dependiente de la Secretaría Municipal de Desarrollo Económico
- Nota 3: A partir del Anuario 2020 se realizó ajustes en los datos en base a una revisión entre la Administración Tributaria Municipal y la Secretaría Municipal de Finanzas
- Nota 4: La información fue generada por las siguientes unidades y/o sistemas: Administración Tributaria Municipal - Sistema de Soporte Gerencial RUAT (inmuebles y vehículos) - Dirección de Tecnologías de la Información y Gobierno Abierto - Sistema Génesis - Sistema Cero Papel - Secretaría Municipal de Desarrollo Económico

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c499-empadronamiento-de-nuevos-contribuyentes/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=499&o=c`, API `GET cuadro/499`).
