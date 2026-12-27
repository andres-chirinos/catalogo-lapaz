---
type: Dataset
title: PROCESOS LABORALES SEGÚN ESTADO DE SITUACIÓN
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PROCESOS LABORALES SEGÚN ESTADO DE SITUACIÓN, 2010
  - 2021 (p) ((En número)). Fuente: Despacho Alcalde Municipal - Dirección General de Asuntos Jurídicos.'
resource: /nodes/c8-procesos-laborales-segun-estado-de-situacion/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c8-procesos-laborales-segun-estado-de-situacion/datapackage.yaml
  title: Contrato Frictionless Data Package de PROCESOS LABORALES SEGÚN ESTADO DE SITUACIÓN
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=8&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=8
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c8-procesos-laborales-segun-estado-de-situacion/datapackage.yaml
    sha256: 1c9f1bc493a0944af04bd9808c846c0f7b16061f2778a4b4dcec5b11b60a09b1
  distributions:
  - path: /nodes/c8-procesos-laborales-segun-estado-de-situacion/data.csv
    sha256: 0893a5f40ce5c25449a64239eac7ff007fddba7398de77c4f68825bdea7d4a9c
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PROCESOS LABORALES SEGÚN ESTADO DE SITUACIÓN

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PROCESOS LABORALES SEGÚN ESTADO DE SITUACIÓN, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `8` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Despacho Alcalde Municipal - Dirección General de Asuntos Jurídicos
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-24T20:10:12.038Z`
- **Registros extraídos:** 48 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c8-procesos-laborales-segun-estado-de-situacion/datapackage.yaml) y [`data.csv`](../nodes/c8-procesos-laborales-segun-estado-de-situacion/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Información recabada hasta marzo de 2025, en cumplimiento a la modificación del MOF y remitidos a Recursos Humanos

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c8-procesos-laborales-segun-estado-de-situacion/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=8&o=c`, API `GET cuadro/8`).
