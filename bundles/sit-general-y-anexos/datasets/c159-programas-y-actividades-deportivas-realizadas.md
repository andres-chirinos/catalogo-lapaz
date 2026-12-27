---
type: Dataset
title: PROGRAMAS Y ACTIVIDADES DEPORTIVAS REALIZADAS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PROGRAMAS Y ACTIVIDADES DEPORTIVAS REALIZADAS, 2010
  - 2021 (p) ((En número de actividades)). Fuente: Secretaría Municipal de Desarrollo Humano - Dirección
  de Salud y Deportes.'
resource: /nodes/c159-programas-y-actividades-deportivas-realizadas/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-4
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c159-programas-y-actividades-deportivas-realizadas/datapackage.yaml
  title: Contrato Frictionless Data Package de PROGRAMAS Y ACTIVIDADES DEPORTIVAS REALIZADAS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=159&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=159
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c159-programas-y-actividades-deportivas-realizadas/datapackage.yaml
    sha256: 18c13c55b69657e3b04f3eef7835c4a598c4fe394e2d59dde6a30606a9d00b4e
  distributions:
  - path: /nodes/c159-programas-y-actividades-deportivas-realizadas/data.csv
    sha256: f68691ddbc91100572030c0a7bcbd966af434e5f7d4096315fe5cd59d49bd363
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PROGRAMAS Y ACTIVIDADES DEPORTIVAS REALIZADAS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PROGRAMAS Y ACTIVIDADES DEPORTIVAS REALIZADAS, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `159` (Capítulo 4: Anexos)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes
- **Unidad de medida:** (En número de actividades)
- **Última actualización SIT:** `2026-05-26T15:52:05.264Z`
- **Registros extraídos:** 64 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c159-programas-y-actividades-deportivas-realizadas/datapackage.yaml) y [`data.csv`](../nodes/c159-programas-y-actividades-deportivas-realizadas/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: En la gestión 2011 por motivos del megadeslizamiento la actividad por el día de la mujer quedo suspendida
- (1) Proyecto/actividad implementado en la gestión 2013,2014 y 2015
- (2) Proyecto/actividad de la cual la Dirección de Deportes es Coorganizadora, en el caso de la Carrera ERBOL y la carrera pedestre INSEF solo el primer año
- (3) Proyecto/Actividad que se realizó sin la coorganización de la Dirección de Deportes
- (4) Proyecto/Actividad que se realizó en la gestión 2011-2012 y se implementó con adultos mayores en la gestión 2015
- (5) Proyecto/Actividad que se realizó en la gestión 2014
- (6) Proyecto/Actividad que se realizó en la gestión 2013 - 2015
- (7) Proyecto/Actividad que se realizó en la gestión 2015
- (8) Proyecto/Actividad que se reportan e implementan en la gestión 2018
- (9) Proyecto/Actividad que se reportan se dio continuidad en la gestión 2019
- ERBOL: Educación Radiofónica de Bolivia
- INSEF: Instituto Superior de Educación Física
- n.d.: No disponible
- n.r.: No realizado

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c159-programas-y-actividades-deportivas-realizadas/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=159&o=c`, API `GET cuadro/159`).
