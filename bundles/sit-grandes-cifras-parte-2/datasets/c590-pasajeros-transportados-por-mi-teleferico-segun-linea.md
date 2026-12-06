---
type: Dataset
title: PASAJEROS TRANSPORTADOS POR "MI TELEFÉRICO" SEGÚN LINEA
description: 'PASAJEROS TRANSPORTADOS POR "MI TELEFÉRICO", 2017-2023 ((En número)). Fuente: Empresa Estatal
  de Transporte por Cable "Mi Teleferico".'
resource: /nodes/c590-pasajeros-transportados-por-mi-teleferico-segun-linea/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c590-pasajeros-transportados-por-mi-teleferico-segun-linea/datapackage.yaml
  title: Contrato Frictionless Data Package de PASAJEROS TRANSPORTADOS POR "MI TELEFÉRICO" SEGÚN LINEA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=590&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=590
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c590-pasajeros-transportados-por-mi-teleferico-segun-linea/datapackage.yaml
    sha256: 5c734a6f5ec5b62926105aa5fda1facda726e3b051bf868c3a04f07808c84f55
  distributions:
  - path: /nodes/c590-pasajeros-transportados-por-mi-teleferico-segun-linea/data.csv
    sha256: 20af0ac7da53d3848fa6fb07b3ea7e1b11095b63ec8c062cb42359fc2418eec7
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2017-01-01'
      end: '2023-12-31'
---

# PASAJEROS TRANSPORTADOS POR "MI TELEFÉRICO" SEGÚN LINEA

PASAJEROS TRANSPORTADOS POR "MI TELEFÉRICO", 2017-2023.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `590` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Empresa Estatal de Transporte por Cable "Mi Teleferico"
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2025-05-30T18:53:47.895Z`
- **Registros extraídos:** 96 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c590-pasajeros-transportados-por-mi-teleferico-segun-linea/datapackage.yaml) y [`data.csv`](../nodes/c590-pasajeros-transportados-por-mi-teleferico-segun-linea/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: En el 2017 aún no se incorporan las líneas Blanca, Celeste, Morada, Café y Plateada
- Nota 2: En el 2018 aún no se incorpora la línea plateada

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c590-pasajeros-transportados-por-mi-teleferico-segun-linea/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=590&o=c`, API `GET cuadro/590`).
