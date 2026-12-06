---
type: Dataset
title: PROCESOS DE EXPROPIACIÓN CULMINADOS CON RESOLUCIÓN MUNICIPAL SEGÚN MACRODISTRITO, PROGRAMA Y DIRECCIÓN
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PROCESOS DE EXPROPIACIÓN CULMINADOS CON RESOLUCIÓN
  MUNICIPAL SEGÚN MACRODISTRITO, PROGRAMA Y DIRECCIÓN, 2010 - 2021 (p) ((En número)). Fuente: Despacho
  Alcalde Municipal - Dirección General de Asuntos Jurídicos.'
resource: /nodes/c11-procesos-de-expropiacion-culminados-con-resolucion-municipal-segun-macr/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c11-procesos-de-expropiacion-culminados-con-resolucion-municipal-segun-macr/datapackage.yaml
  title: Contrato Frictionless Data Package de PROCESOS DE EXPROPIACIÓN CULMINADOS CON RESOLUCIÓN MUNICIPAL
    SEGÚN MACRODISTRITO, PROGRAMA Y DIRECCIÓN
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=11&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=11
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c11-procesos-de-expropiacion-culminados-con-resolucion-municipal-segun-macr/datapackage.yaml
    sha256: 6cf8848adaf3c96300a148963d7d38a6ee14001455b39a679c9c961625ed5979
  distributions:
  - path: /nodes/c11-procesos-de-expropiacion-culminados-con-resolucion-municipal-segun-macr/data.csv
    sha256: 71880ec3712ee24b94ad99864075360141c5d7aaaba3cea469e9e2fd89c944bc
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PROCESOS DE EXPROPIACIÓN CULMINADOS CON RESOLUCIÓN MUNICIPAL SEGÚN MACRODISTRITO, PROGRAMA Y DIRECCIÓN

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PROCESOS DE EXPROPIACIÓN CULMINADOS CON RESOLUCIÓN MUNICIPAL SEGÚN MACRODISTRITO, PROGRAMA Y DIRECCIÓN, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `11` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Despacho Alcalde Municipal - Dirección General de Asuntos Jurídicos
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-24T20:16:27.425Z`
- **Registros extraídos:** 176 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c11-procesos-de-expropiacion-culminados-con-resolucion-municipal-segun-macr/datapackage.yaml) y [`data.csv`](../nodes/c11-procesos-de-expropiacion-culminados-con-resolucion-municipal-segun-macr/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Para las gestiones 2015, 2016, 2017 y 2021 solamente se concluyeron los procesos de expropiación con Resolución Municipal de la Dirección General de Asuntos Jurídicos del Gobierno Autónomo Municipal de La Paz

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c11-procesos-de-expropiacion-culminados-con-resolucion-municipal-segun-macr/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=11&o=c`, API `GET cuadro/11`).
