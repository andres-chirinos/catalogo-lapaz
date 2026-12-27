---
type: Dataset
title: PROCESOS COACTIVOS FISCALES SEGÚN ESTADO DE SITUACIÓN
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PROCESOS COACTIVOS FISCALES SEGÚN ESTADO DE SITUACIÓN,
  2010 - 2021 (p) ((En número)). Fuente: Despacho Alcalde Municipal - Dirección General de Asuntos Jurídicos.'
resource: /nodes/c9-procesos-coactivos-fiscales-segun-estado-de-situacion/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c9-procesos-coactivos-fiscales-segun-estado-de-situacion/datapackage.yaml
  title: Contrato Frictionless Data Package de PROCESOS COACTIVOS FISCALES SEGÚN ESTADO DE SITUACIÓN
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=9&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=9
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c9-procesos-coactivos-fiscales-segun-estado-de-situacion/datapackage.yaml
    sha256: 848f330022424c2a47f6092d23f45303f92e95720c5f119eb70166717528d5f6
  distributions:
  - path: /nodes/c9-procesos-coactivos-fiscales-segun-estado-de-situacion/data.csv
    sha256: 5e6c072985d70bb305f7a7eba6cfb6b10596351fe549c67e3af1cedb811d9d15
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PROCESOS COACTIVOS FISCALES SEGÚN ESTADO DE SITUACIÓN

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PROCESOS COACTIVOS FISCALES SEGÚN ESTADO DE SITUACIÓN, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `9` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Despacho Alcalde Municipal - Dirección General de Asuntos Jurídicos
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-24T20:11:37.970Z`
- **Registros extraídos:** 48 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c9-procesos-coactivos-fiscales-segun-estado-de-situacion/datapackage.yaml) y [`data.csv`](../nodes/c9-procesos-coactivos-fiscales-segun-estado-de-situacion/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: La resolución de los procesos jurídicos no tiene tiempo determinado

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c9-procesos-coactivos-fiscales-segun-estado-de-situacion/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=9&o=c`, API `GET cuadro/9`).
