---
type: Dataset
title: PROGRAMAS DE DEPORTE FORMATIVO (1) POR ACTIVIDAD
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: BENEFICIARIOS DE LOS PROGRAMAS DE DEPORTE FORMATIVO
  (1), 2010 - 2021 (p) ((En número de actividades y personas)). Fuente: Secretaría Municipal de Desarrollo
  Humano - Dirección de Salud y Deportes.'
resource: /nodes/c150-programas-de-deporte-formativo-1-por-actividad/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c150-programas-de-deporte-formativo-1-por-actividad/datapackage.yaml
  title: Contrato Frictionless Data Package de PROGRAMAS DE DEPORTE FORMATIVO (1) POR ACTIVIDAD
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=150&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=150
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c150-programas-de-deporte-formativo-1-por-actividad/datapackage.yaml
    sha256: bb9ce521b0cc473600ac1c547f621c479313f82be08761ea9db9cf91281c3c8e
  distributions:
  - path: /nodes/c150-programas-de-deporte-formativo-1-por-actividad/data.csv
    sha256: 7c3c8a70db68c951b627a2efb9cd22ef82026cc566348e091a1c3b5e57fa8947
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PROGRAMAS DE DEPORTE FORMATIVO (1) POR ACTIVIDAD

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: BENEFICIARIOS DE LOS PROGRAMAS DE DEPORTE FORMATIVO (1), 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `150` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes
- **Unidad de medida:** (En número de actividades y personas)
- **Última actualización SIT:** `2026-05-21T16:37:59.555Z`
- **Registros extraídos:** 128 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c150-programas-de-deporte-formativo-1-por-actividad/datapackage.yaml) y [`data.csv`](../nodes/c150-programas-de-deporte-formativo-1-por-actividad/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: No se realizaron actividades por la emergencia sanitaria de COVID-19
- Nota 2: En la gestión 2022 solo se beneficiaron en las actividades de las Escuelas Deportivas
- (1) Son juegos corporales psicomotrices para niños de primaria de diferentes unidades educativas, por ejemplo se realizan actividades de gimnasia rítmica y rondas infantiles
- (2) Se incorporó el Campeonato Infantil de futbol (Copa La Paz Líder)
- n.r.: No se realizo

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c150-programas-de-deporte-formativo-1-por-actividad/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=150&o=c`, API `GET cuadro/150`).
