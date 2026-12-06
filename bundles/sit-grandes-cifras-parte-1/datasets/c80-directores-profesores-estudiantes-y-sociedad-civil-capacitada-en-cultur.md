---
type: Dataset
title: DIRECTORES, PROFESORES, ESTUDIANTES Y SOCIEDAD CIVIL CAPACITADA EN CULTURA CIUDADANA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: DIRECTORES, PROFESORES, ESTUDIANTES Y SOCIEDAD CIVIL
  CAPACITADA EN CULTURA CIUDADANA, 2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Culturas
  y Turismo - Dirección de Formación Cultural y Fomento a la Ciudadanía, Secretaría Municipal de Movilidad
  y Seguridad Ciudadana - Dirección de Seguridad Ciudadana con Comunidad..'
resource: /nodes/c80-directores-profesores-estudiantes-y-sociedad-civil-capacitada-en-cultur/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c80-directores-profesores-estudiantes-y-sociedad-civil-capacitada-en-cultur/datapackage.yaml
  title: Contrato Frictionless Data Package de DIRECTORES, PROFESORES, ESTUDIANTES Y SOCIEDAD CIVIL CAPACITADA
    EN CULTURA CIUDADANA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=80&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=80
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c80-directores-profesores-estudiantes-y-sociedad-civil-capacitada-en-cultur/datapackage.yaml
    sha256: 0d058fc2b2ae2cc33a5f38e17e977a7d3149ce95ede045d35c59fb6ee42c6448
  distributions:
  - path: /nodes/c80-directores-profesores-estudiantes-y-sociedad-civil-capacitada-en-cultur/data.csv
    sha256: 1b1ee8ff0988d436e42c127d33031c1f85f90ce9386e23c50fd051a402f737e0
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# DIRECTORES, PROFESORES, ESTUDIANTES Y SOCIEDAD CIVIL CAPACITADA EN CULTURA CIUDADANA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: DIRECTORES, PROFESORES, ESTUDIANTES Y SOCIEDAD CIVIL CAPACITADA EN CULTURA CIUDADANA, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `80` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Culturas y Turismo - Dirección de Formación Cultural y Fomento a la Ciudadanía, Secretaría Municipal de Movilidad y Seguridad Ciudadana - Dirección de Seguridad Ciudadana con Comunidad.
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-11-16T21:12:29.288Z`
- **Registros extraídos:** 320 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c80-directores-profesores-estudiantes-y-sociedad-civil-capacitada-en-cultur/datapackage.yaml) y [`data.csv`](../nodes/c80-directores-profesores-estudiantes-y-sociedad-civil-capacitada-en-cultur/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: La Dirección de Culturas reporta las actividades realizadas bajo su dependencia hasta julio de 2025. Posteriormente, las funciones pasan a dependencia de la Dirección de Seguridad Ciudadana
- (1) A partir de la gestión 2021 con la nueva reestructuración del GAMLP la Dirección pasa a nombrarse Dirección de Formación Cultural y Fomento a la Ciudadanía
- ANAPOL: Academia Nacional de Policias
- SAR: Organización de Voluntarios de Salvamento y Rescate
- FAB: Fuerza Aérea Boliviana
- GAMLP: Gobierno Autónomo Municipal de La Paz
- CARES: Centros de Alto Rendimiento Educativo
- n.d.: No disponible

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c80-directores-profesores-estudiantes-y-sociedad-civil-capacitada-en-cultur/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=80&o=c`, API `GET cuadro/80`).
