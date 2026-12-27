---
type: Dataset
title: CARRERA DE COCHECITOS SIN MOTOR SEGÚN CATEGORÍA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CARRERA DE COCHECITOS SIN MOTOR SEGÚN CATEGORÍA,
  2010 - 2021 (p) ((En número de participantes)). Fuente: Secretaría Municipal de Desarrollo Humano -
  Dirección de Salud y Deportes.'
resource: /nodes/c147-carrera-de-cochecitos-sin-motor-segun-categoria/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c147-carrera-de-cochecitos-sin-motor-segun-categoria/datapackage.yaml
  title: Contrato Frictionless Data Package de CARRERA DE COCHECITOS SIN MOTOR SEGÚN CATEGORÍA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=147&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=147
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c147-carrera-de-cochecitos-sin-motor-segun-categoria/datapackage.yaml
    sha256: dba152428c5b4dbbf91229c2ca86eee49b0bc74e76e309b33381ebac746a53d8
  distributions:
  - path: /nodes/c147-carrera-de-cochecitos-sin-motor-segun-categoria/data.csv
    sha256: 245e68c297bfe260a860b1ee4a2208a66cad8eda2a3e58c839483cee0c088cab
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CARRERA DE COCHECITOS SIN MOTOR SEGÚN CATEGORÍA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CARRERA DE COCHECITOS SIN MOTOR SEGÚN CATEGORÍA, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `147` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes
- **Unidad de medida:** (En número de participantes)
- **Última actualización SIT:** `2026-05-21T16:28:59.833Z`
- **Registros extraídos:** 144 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c147-carrera-de-cochecitos-sin-motor-segun-categoria/datapackage.yaml) y [`data.csv`](../nodes/c147-carrera-de-cochecitos-sin-motor-segun-categoria/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: La carrera tiene un distancia aproximada de 3 km desde el macrodistrito Max Paredes al Centro
- (1) En la gestión 2014 se implementa la Categoría Libre Cat 'E' (sin restricciones de edad)
- (2) En la gestión 2015 se implementa la Categoría Especial Libre (padres e hijos hasta 12 años)
- (3) En la gestión 2016 se implementa la Categoría Senior
- (4) En la gestión 2018 se implementa la Categoría Especial (niños de 6 a 12 años acompañados por una persona mayor 16 años) cat. 'D'
- (5) Categoría Especial (mamás y junior exhibición - decoración) (5) - cat.'F'
- n.a.: No aplica

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c147-carrera-de-cochecitos-sin-motor-segun-categoria/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=147&o=c`, API `GET cuadro/147`).
