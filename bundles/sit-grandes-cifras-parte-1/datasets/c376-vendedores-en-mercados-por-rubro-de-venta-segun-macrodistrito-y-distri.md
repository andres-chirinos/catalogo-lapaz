---
type: Dataset
title: VENDEDORES EN MERCADOS POR RUBRO DE VENTA SEGÚN MACRODISTRITO Y DISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: VENDEDORES EN MERCADOS POR RUBRO DE VENTA SEGÚN MACRODISTRITO
  Y DISTRITO, 2010 - 2021 (p) ((En número de vendedores)). Fuente: Secretaría Municipal de Desarrollo
  Económico - Dirección de Actividades Económicas y Mercados.'
resource: /nodes/c376-vendedores-en-mercados-por-rubro-de-venta-segun-macrodistrito-y-distri/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c376-vendedores-en-mercados-por-rubro-de-venta-segun-macrodistrito-y-distri/datapackage.yaml
  title: Contrato Frictionless Data Package de VENDEDORES EN MERCADOS POR RUBRO DE VENTA SEGÚN MACRODISTRITO
    Y DISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=376&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=376
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c376-vendedores-en-mercados-por-rubro-de-venta-segun-macrodistrito-y-distri/datapackage.yaml
    sha256: 0cfb9238748bdae1bb1389a9131141f0da4d90c6157910cf9ab52ce4118e69ed
  distributions:
  - path: /nodes/c376-vendedores-en-mercados-por-rubro-de-venta-segun-macrodistrito-y-distri/data.csv
    sha256: 9c34e124e897d63a18cdeb2a0773fe35f32bcc1626080b725fec1beb3ed8545d
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# VENDEDORES EN MERCADOS POR RUBRO DE VENTA SEGÚN MACRODISTRITO Y DISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: VENDEDORES EN MERCADOS POR RUBRO DE VENTA SEGÚN MACRODISTRITO Y DISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `376` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Económico - Dirección de Actividades Económicas y Mercados
- **Unidad de medida:** (En número de vendedores)
- **Última actualización SIT:** `2026-09-08T20:52:40.605Z`
- **Registros extraídos:** 320 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c376-vendedores-en-mercados-por-rubro-de-venta-segun-macrodistrito-y-distri/datapackage.yaml) y [`data.csv`](../nodes/c376-vendedores-en-mercados-por-rubro-de-venta-segun-macrodistrito-y-distri/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c376-vendedores-en-mercados-por-rubro-de-venta-segun-macrodistrito-y-distri/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=376&o=c`, API `GET cuadro/376`).
