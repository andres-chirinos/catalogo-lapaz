---
type: Dataset
title: CARACTERÍSTICAS GENERALES DE LAS CANCHAS SEGÚN DISTRITO Y CAMPO DEPORTIVO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CARACTERÍSTICAS GENERALES DE LAS CANCHAS SEGÚN DISTRITO
  Y CAMPO DEPORTIVO, 2013. Fuente: Secretaría Municipal de Planificación - Dirección de Investigación,
  Información y Estadísticas Municipales - Censo Municipal de Instalaciones Deportivas 2013.'
resource: /nodes/c346-caracteristicas-generales-de-las-canchas-segun-distrito-y-campo-deport/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-4
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c346-caracteristicas-generales-de-las-canchas-segun-distrito-y-campo-deport/datapackage.yaml
  title: Contrato Frictionless Data Package de CARACTERÍSTICAS GENERALES DE LAS CANCHAS SEGÚN DISTRITO
    Y CAMPO DEPORTIVO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=346&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=346
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c346-caracteristicas-generales-de-las-canchas-segun-distrito-y-campo-deport/datapackage.yaml
    sha256: bf927791c4b0b057d9317eb1d7923146b51131cb5469ad17dd4816c0fb58d203
  distributions:
  - path: /nodes/c346-caracteristicas-generales-de-las-canchas-segun-distrito-y-campo-deport/data.csv
    sha256: de7dcce1054e0d8b70caf1dde5209683317ae626fd2858b1a01545f116a95362
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2013-01-01'
      end: '2013-12-31'
---

# CARACTERÍSTICAS GENERALES DE LAS CANCHAS SEGÚN DISTRITO Y CAMPO DEPORTIVO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CARACTERÍSTICAS GENERALES DE LAS CANCHAS SEGÚN DISTRITO Y CAMPO DEPORTIVO, 2013.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `346` (Capítulo 4: Anexos)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Censo Municipal de Instalaciones Deportivas 2013
- **Unidad de medida:** No especificada
- **Última actualización SIT:** `2024-09-24T18:14:07.564Z`
- **Registros extraídos:** 391 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c346-caracteristicas-generales-de-las-canchas-segun-distrito-y-campo-deport/datapackage.yaml) y [`data.csv`](../nodes/c346-caracteristicas-generales-de-las-canchas-segun-distrito-y-campo-deport/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c346-caracteristicas-generales-de-las-canchas-segun-distrito-y-campo-deport/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=346&o=c`, API `GET cuadro/346`).
