---
type: Dataset
title: PERSONAS QUE ASISTIERON A LAS BIBLIOTECAS MUNICIPALES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PERSONAS QUE ASISTIERON A LAS BIBLIOTECAS MUNICIPALES,
  2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Culturas - Dirección de Espacios Culturales
  y Formación Cultural.'
resource: /nodes/c418-personas-que-asistieron-a-las-bibliotecas-municipales/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c418-personas-que-asistieron-a-las-bibliotecas-municipales/datapackage.yaml
  title: Contrato Frictionless Data Package de PERSONAS QUE ASISTIERON A LAS BIBLIOTECAS MUNICIPALES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=418&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=418
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c418-personas-que-asistieron-a-las-bibliotecas-municipales/datapackage.yaml
    sha256: 939134e9a2d85077368e04869badeaa0a369e80ae5f73eb298fd860daeb63fa6
  distributions:
  - path: /nodes/c418-personas-que-asistieron-a-las-bibliotecas-municipales/data.csv
    sha256: 47bd5f8aa58e8acd294763acaa0673fcd5fd50cb17aa5b54edc67e9d4ff7096c
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PERSONAS QUE ASISTIERON A LAS BIBLIOTECAS MUNICIPALES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PERSONAS QUE ASISTIERON A LAS BIBLIOTECAS MUNICIPALES, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `418` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Culturas - Dirección de Espacios Culturales y Formación Cultural
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-11T20:05:43.210Z`
- **Registros extraídos:** 160 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c418-personas-que-asistieron-a-las-bibliotecas-municipales/datapackage.yaml) y [`data.csv`](../nodes/c418-personas-que-asistieron-a-las-bibliotecas-municipales/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Las Visitas Guiadas consisten en realizar un circuito con los visitantes por las diferentes salas y bibliotecas de municipales con el objetivo de vincular a la comunidad, estudiantes universitarios, escolar e inicial con dichos espacios
- (2) La Extensión Bibliotecaria es el conjunto de actividades generadas y planificadas transversalmente en los diferentes espacios culturales de la UBIM, servicio que tiene principal objetivo promocionar la lectura en la comunidad, fomentar la programación sociocultural, física y geográfica; salir de su espacio habitual del servicio de préstamo bibliográfico; desarrollando conjuntamente con la población actividades de apoyo pedagógico, generar clubes de lectura, educación permanente, charlas, talleres, cursos, etc.

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c418-personas-que-asistieron-a-las-bibliotecas-municipales/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=418&o=c`, API `GET cuadro/418`).
