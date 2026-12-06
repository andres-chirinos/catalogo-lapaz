---
type: Dataset
title: CABINAS Y TORRES CONSTRUIDAS PARA EL TRANSPORTE POR CABLE "MI TELEFÉRICO" SEGÚN LINEA
description: 'DEPARTAMENTO DE LA PAZ: NÚMERO DE CABINAS Y TORRES CONSTRUIDAS PARA EL TRANSPORTE DE PASAJEROS
  POR CABLE, POR DEPARTAMENTO Y LINEA, 2021 (p) ((En número)). Fuente: Empresa Estatal de Transporte por
  Cable "Mi Teleferico".'
resource: /nodes/c589-cabinas-y-torres-construidas-para-el-transporte-por-cable-mi-teleferic/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c589-cabinas-y-torres-construidas-para-el-transporte-por-cable-mi-teleferic/datapackage.yaml
  title: Contrato Frictionless Data Package de CABINAS Y TORRES CONSTRUIDAS PARA EL TRANSPORTE POR CABLE
    "MI TELEFÉRICO" SEGÚN LINEA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=589&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=589
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c589-cabinas-y-torres-construidas-para-el-transporte-por-cable-mi-teleferic/datapackage.yaml
    sha256: 9df07dfc55c5a118ec1049a5b00ae28e5d21d5f5788f0832c500b5617e62c754
  distributions:
  - path: /nodes/c589-cabinas-y-torres-construidas-para-el-transporte-por-cable-mi-teleferic/data.csv
    sha256: bfba4431e7ce687cf6a41891135fff10a24c4bf929b3c5bb8b47323469f73399
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2024-01-01'
      end: '2024-12-31'
---

# CABINAS Y TORRES CONSTRUIDAS PARA EL TRANSPORTE POR CABLE "MI TELEFÉRICO" SEGÚN LINEA

DEPARTAMENTO DE LA PAZ: NÚMERO DE CABINAS Y TORRES CONSTRUIDAS PARA EL TRANSPORTE DE PASAJEROS POR CABLE, POR DEPARTAMENTO Y LINEA, 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `589` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Empresa Estatal de Transporte por Cable "Mi Teleferico"
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2025-05-30T17:54:36.758Z`
- **Registros extraídos:** 20 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c589-cabinas-y-torres-construidas-para-el-transporte-por-cable-mi-teleferic/datapackage.yaml) y [`data.csv`](../nodes/c589-cabinas-y-torres-construidas-para-el-transporte-por-cable-mi-teleferic/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c589-cabinas-y-torres-construidas-para-el-transporte-por-cable-mi-teleferic/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=589&o=c`, API `GET cuadro/589`).
