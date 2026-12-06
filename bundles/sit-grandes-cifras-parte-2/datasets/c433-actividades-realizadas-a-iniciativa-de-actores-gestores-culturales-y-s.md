---
type: Dataset
title: ACTIVIDADES REALIZADAS A INICIATIVA DE ACTORES, GESTORES CULTURALES Y SOCIEDAD EN GENERAL
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ACTIVIDADES REALIZADAS A INICIATIVA DE ACTORES, GESTORES
  CULTURALES Y SOCIEDAD EN GENERAL, 2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Culturas
  - Dirección de Promoción de la Diversidad Cultural y Patrimonio Inmaterial.'
resource: /nodes/c433-actividades-realizadas-a-iniciativa-de-actores-gestores-culturales-y-s/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c433-actividades-realizadas-a-iniciativa-de-actores-gestores-culturales-y-s/datapackage.yaml
  title: Contrato Frictionless Data Package de ACTIVIDADES REALIZADAS A INICIATIVA DE ACTORES, GESTORES
    CULTURALES Y SOCIEDAD EN GENERAL
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=433&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=433
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c433-actividades-realizadas-a-iniciativa-de-actores-gestores-culturales-y-s/datapackage.yaml
    sha256: e29054ec9d2a468673afff24389df7c855bc439bf30da2c7906fc1a0e43b41fe
  distributions:
  - path: /nodes/c433-actividades-realizadas-a-iniciativa-de-actores-gestores-culturales-y-s/data.csv
    sha256: 3a2f0db4fde8f6a01162d398e8f15ad36919fcfa03162c45be335b4af3cb3f9b
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# ACTIVIDADES REALIZADAS A INICIATIVA DE ACTORES, GESTORES CULTURALES Y SOCIEDAD EN GENERAL

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ACTIVIDADES REALIZADAS A INICIATIVA DE ACTORES, GESTORES CULTURALES Y SOCIEDAD EN GENERAL, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `433` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Culturas - Dirección de Promoción de la Diversidad Cultural y Patrimonio Inmaterial
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-10-06T20:40:24.850Z`
- **Registros extraídos:** 192 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c433-actividades-realizadas-a-iniciativa-de-actores-gestores-culturales-y-s/datapackage.yaml) y [`data.csv`](../nodes/c433-actividades-realizadas-a-iniciativa-de-actores-gestores-culturales-y-s/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Las actividades culturales en la gestión 2020 se redujeron a 3 (Día del heroismo Paceño el 29 de enero, celebración de la libertad paceña en 16 de julio y los conciertos de villancicos en diciembre, debido a las restricciones sanitarias por la pandemia de COVID-19
- (2) En la gestión 2021 continuaron las restricciones por pandemia, es a partir del mes de agosto que se volvieron a tener eventos presenciales pero con aforo limitado
- (3) A partir de la gestión 2024 se adopta una nueva clasificación de las actividades de promoción cultural, que constan de: Actividades del calendario cívico, Actividades del calendario folklórico, Actividades del calendario cultural, Otras actividades de promoción cultural

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c433-actividades-realizadas-a-iniciativa-de-actores-gestores-culturales-y-s/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=433&o=c`, API `GET cuadro/433`).
