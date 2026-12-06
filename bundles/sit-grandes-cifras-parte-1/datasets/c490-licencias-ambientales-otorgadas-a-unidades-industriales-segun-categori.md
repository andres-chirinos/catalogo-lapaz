---
type: Dataset
title: LICENCIAS AMBIENTALES OTORGADAS A UNIDADES INDUSTRIALES, SEGÚN CATEGORÍA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: LICENCIAS AMBIENTALES OTORGADAS A UNIDADES INDUSTRIALES,
  SEGÚN CATEGORÍA, 2010 - 2021 (p) ((En número)). Fuente: Autoridad Ambiental Municipal.'
resource: /nodes/c490-licencias-ambientales-otorgadas-a-unidades-industriales-segun-categori/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c490-licencias-ambientales-otorgadas-a-unidades-industriales-segun-categori/datapackage.yaml
  title: Contrato Frictionless Data Package de LICENCIAS AMBIENTALES OTORGADAS A UNIDADES INDUSTRIALES,
    SEGÚN CATEGORÍA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=490&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=490
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c490-licencias-ambientales-otorgadas-a-unidades-industriales-segun-categori/datapackage.yaml
    sha256: 20a0eb0c97acc3df039df520c695051d29dbdaa5d77dc5f074f3539974ee7396
  distributions:
  - path: /nodes/c490-licencias-ambientales-otorgadas-a-unidades-industriales-segun-categori/data.csv
    sha256: 3213da1f3cffeec631a211659f029d3aa4ecda29bc82464a93893a6087aa07db
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# LICENCIAS AMBIENTALES OTORGADAS A UNIDADES INDUSTRIALES, SEGÚN CATEGORÍA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: LICENCIAS AMBIENTALES OTORGADAS A UNIDADES INDUSTRIALES, SEGÚN CATEGORÍA, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `490` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Autoridad Ambiental Municipal
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-11T23:25:21.976Z`
- **Registros extraídos:** 48 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c490-licencias-ambientales-otorgadas-a-unidades-industriales-segun-categori/datapackage.yaml) y [`data.csv`](../nodes/c490-licencias-ambientales-otorgadas-a-unidades-industriales-segun-categori/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Las Categorías de las industrias se definen en base a lo establecido en el Anexo 1 del Reglamento Ambiental para el Sector Industrial Manufacturero - RASIM, donde se tienen las siguientes categorías: I. Las industrias en proyecto de: a) Categorías 1 y 2, requieren de un Estudio de Evaluación de Impacto Ambiental y Plan de Manejo Ambiental, la aprobación de los mismos representa su Licencia Ambiental b) Categoría 3, requieren de una Descripción del Proyecto y Plan de Manejo Ambiental, la aprobación del mismo representa su Licencia Ambiental c) Categoría 4, no requieren cumplir con otras disposiciones, por lo que la categorización de su Registro Ambiental Industrial es la Licencia Ambiental II. Las industrias en operación de: a) Categorías 1, 2 y 3, requieren de un Manifiesto Ambiental Industrial y un Plan de Manejo Ambiental, la aprobación de los mismos representa su Licencia Ambiental b) Categoría 4, no requieren cumplir con otras disposiciones por lo que la categorización de su Registro Ambiental Industrial es la Licencia Ambiental
- Nota 2: Las Industrias de Categoría 3, se establecen según lo especificado en el Anexo 1 del RASIM, respecto al tipo de producción, la capacidad instalada de las maquinarias y los insumos y materia prima que se requiere para el desarrollo de la actividad. Las industrias de Categoría 3 requieren de la Aprobación de su Manifiesto Ambiental Industrial - Plan de Manejo Ambiental cuando se encuentran en etapa de operación y de la aprobación de su Descripción del Proyecto y Plan de Manejo Ambiental cuando se encuentran en etapa de diseño o proyecto, para obtener su Licencia Ambiental
- RASIM: Reglamento Ambiental para el Sector Industrial Manufacturero

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c490-licencias-ambientales-otorgadas-a-unidades-industriales-segun-categori/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=490&o=c`, API `GET cuadro/490`).
