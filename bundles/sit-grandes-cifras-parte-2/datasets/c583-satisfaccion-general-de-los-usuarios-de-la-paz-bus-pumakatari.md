---
type: Dataset
title: SATISFACCIÓN GENERAL DE LOS USUARIOS DE "LA PAZ BUS - PUMAKATARI"
description: 'SATISFACCIÓN GENERAL DE LOS USUARIOS DE "LA PAZ BUS - PUMAKATARI" ((En porcentaje)). Fuente:
  Servicio de Transporte Municipal.'
resource: /nodes/c583-satisfaccion-general-de-los-usuarios-de-la-paz-bus-pumakatari/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c583-satisfaccion-general-de-los-usuarios-de-la-paz-bus-pumakatari/datapackage.yaml
  title: Contrato Frictionless Data Package de SATISFACCIÓN GENERAL DE LOS USUARIOS DE "LA PAZ BUS - PUMAKATARI"
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=583&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=583
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c583-satisfaccion-general-de-los-usuarios-de-la-paz-bus-pumakatari/datapackage.yaml
    sha256: 2efb475f8ba158b0dd842c1bb36d34e6c1f0a5ac15a5fe3db69e12d087b07f9a
  distributions:
  - path: /nodes/c583-satisfaccion-general-de-los-usuarios-de-la-paz-bus-pumakatari/data.csv
    sha256: 6a45e52377760ab74e1c0fb66b098083b4be445aa616f6961d9cdb62c3b7077e
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2015-01-01'
      end: '2025-12-31'
---

# SATISFACCIÓN GENERAL DE LOS USUARIOS DE "LA PAZ BUS - PUMAKATARI"

SATISFACCIÓN GENERAL DE LOS USUARIOS DE "LA PAZ BUS - PUMAKATARI".[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `583` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Servicio de Transporte Municipal
- **Unidad de medida:** (En porcentaje)
- **Última actualización SIT:** `2026-09-11T20:48:07.612Z`
- **Registros extraídos:** 80 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c583-satisfaccion-general-de-los-usuarios-de-la-paz-bus-pumakatari/datapackage.yaml) y [`data.csv`](../nodes/c583-satisfaccion-general-de-los-usuarios-de-la-paz-bus-pumakatari/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- n.d.: No disponible

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c583-satisfaccion-general-de-los-usuarios-de-la-paz-bus-pumakatari/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=583&o=c`, API `GET cuadro/583`).
