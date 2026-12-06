---
type: Dataset
title: DEFUNCIONES SEGÚN SEXO Y GRUPOS DE EDAD
description: 'MUNICIPIO DE LA PAZ: DEFUNCIONES POR AÑO SEGÚN SEXO Y GRUPOS DE EDAD, 2010 - 2022 (p) ((En
  número)). Fuente: Dirección Nacional de Servicio de Registro Cívico - Departamento de Tecnologías y
  Registro Cívico.'
resource: /nodes/c272-defunciones-segun-sexo-y-grupos-de-edad/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c272-defunciones-segun-sexo-y-grupos-de-edad/datapackage.yaml
  title: Contrato Frictionless Data Package de DEFUNCIONES SEGÚN SEXO Y GRUPOS DE EDAD
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=272&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=272
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c272-defunciones-segun-sexo-y-grupos-de-edad/datapackage.yaml
    sha256: ce0e2f4ac9ab54e5086a7c7e8880c09d22c36c5499b867f600ceff1bf334187a
  distributions:
  - path: /nodes/c272-defunciones-segun-sexo-y-grupos-de-edad/data.csv
    sha256: da24dd82c3178441c712a4ee725b1641b8eb775415986a42367a51f454b1d9c3
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# DEFUNCIONES SEGÚN SEXO Y GRUPOS DE EDAD

MUNICIPIO DE LA PAZ: DEFUNCIONES POR AÑO SEGÚN SEXO Y GRUPOS DE EDAD, 2010 - 2022 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `272` (Capítulo 2: Información General)
- **Fuente institucional:** Dirección Nacional de Servicio de Registro Cívico - Departamento de Tecnologías y Registro Cívico
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-29T15:35:30.610Z`
- **Registros extraídos:** 48 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c272-defunciones-segun-sexo-y-grupos-de-edad/datapackage.yaml) y [`data.csv`](../nodes/c272-defunciones-segun-sexo-y-grupos-de-edad/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Elaborado con la Base de Datos del Registro Civil

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c272-defunciones-segun-sexo-y-grupos-de-edad/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=272&o=c`, API `GET cuadro/272`).
