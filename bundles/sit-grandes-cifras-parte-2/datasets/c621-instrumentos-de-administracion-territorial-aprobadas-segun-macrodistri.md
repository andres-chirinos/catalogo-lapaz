---
type: Dataset
title: INSTRUMENTOS DE ADMINISTRACIÓN TERRITORIAL APROBADAS SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INSTRUMENTOS DE ADMINISTRACIÓN TERRITORIAL APROBADAS
  SEGÚN MACRODISTRITO, 2010-2023 ((En número)). Fuente: Secretaría Municipal de Planificación - Dirección
  de Desarrollo y Administración Territorial.'
resource: /nodes/c621-instrumentos-de-administracion-territorial-aprobadas-segun-macrodistri/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c621-instrumentos-de-administracion-territorial-aprobadas-segun-macrodistri/datapackage.yaml
  title: Contrato Frictionless Data Package de INSTRUMENTOS DE ADMINISTRACIÓN TERRITORIAL APROBADAS SEGÚN
    MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=621&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=621
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c621-instrumentos-de-administracion-territorial-aprobadas-segun-macrodistri/datapackage.yaml
    sha256: 23e9cda1694fdb5cc3a0eeebab3420f433d3d7dfe292743f2aeb83481b9b96ba
  distributions:
  - path: /nodes/c621-instrumentos-de-administracion-territorial-aprobadas-segun-macrodistri/data.csv
    sha256: 6fe4b62057c2264307ddfd0aa8fcf646bced129383b4f757260ae90f60e0dcd2
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INSTRUMENTOS DE ADMINISTRACIÓN TERRITORIAL APROBADAS SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INSTRUMENTOS DE ADMINISTRACIÓN TERRITORIAL APROBADAS SEGÚN MACRODISTRITO, 2010-2023.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `621` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Desarrollo y Administración Territorial
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-04-06T19:22:25.364Z`
- **Registros extraídos:** 128 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c621-instrumentos-de-administracion-territorial-aprobadas-segun-macrodistri/datapackage.yaml) y [`data.csv`](../nodes/c621-instrumentos-de-administracion-territorial-aprobadas-segun-macrodistri/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c621-instrumentos-de-administracion-territorial-aprobadas-segun-macrodistri/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=621&o=c`, API `GET cuadro/621`).
