---
type: Dataset
title: CANTIDAD DE AULAS Y ESTUDIANTES SEGÚN MACRODISTRITO Y DEPENDENCIA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NÚMERO DE AULAS Y ESTUDIANTES EFECTIVOS REGISTRADOS
  SEGÚN MACRODISTRITO Y DEPENDENCIA, 2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Planificación
  - Dirección de Investigación, Información y Estadísticas Municipales.'
resource: /nodes/c308-cantidad-de-aulas-y-estudiantes-segun-macrodistrito-y-dependencia/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c308-cantidad-de-aulas-y-estudiantes-segun-macrodistrito-y-dependencia/datapackage.yaml
  title: Contrato Frictionless Data Package de CANTIDAD DE AULAS Y ESTUDIANTES SEGÚN MACRODISTRITO Y DEPENDENCIA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=308&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=308
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c308-cantidad-de-aulas-y-estudiantes-segun-macrodistrito-y-dependencia/datapackage.yaml
    sha256: 226150c679d1c8fb5f840bc4b21396d974899654ecc8a9218d0919c4c1efa658
  distributions:
  - path: /nodes/c308-cantidad-de-aulas-y-estudiantes-segun-macrodistrito-y-dependencia/data.csv
    sha256: 8ae935b112d8eb17ad856dc352fdcd45bbaaa7afeeaf849ca1d07db3f6a9fbe8
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2024-12-31'
---

# CANTIDAD DE AULAS Y ESTUDIANTES SEGÚN MACRODISTRITO Y DEPENDENCIA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NÚMERO DE AULAS Y ESTUDIANTES EFECTIVOS REGISTRADOS SEGÚN MACRODISTRITO Y DEPENDENCIA, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `308` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2025-08-12T20:53:34.285Z`
- **Registros extraídos:** 330 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c308-cantidad-de-aulas-y-estudiantes-segun-macrodistrito-y-dependencia/datapackage.yaml) y [`data.csv`](../nodes/c308-cantidad-de-aulas-y-estudiantes-segun-macrodistrito-y-dependencia/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: El cuadro es elaborado a partir de la base UNACE
- Nota 2: Para las aulas de la gestión 2020 se utilizó la base de UNACE 2019
- UNACE: Unidad de Alimentación Complementaria Escolar

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c308-cantidad-de-aulas-y-estudiantes-segun-macrodistrito-y-dependencia/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=308&o=c`, API `GET cuadro/308`).
