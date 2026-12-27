---
type: Dataset
title: PERSONAL DOCENTE EN EDUCACIÓN REGULAR SEGÚN NIVEL Y CATEGORÍA
description: 'DEPARTAMENTO DE LA PAZ: PERSONAL DOCENTE EN EDUCACIÓN REGULAR SEGÚN NIVEL Y CATEGORÍA ,
  2010 - 2022 (p) ((En número de personas)). Fuente: Ministerio de Educación.'
resource: /nodes/c585-personal-docente-en-educacion-regular-segun-nivel-y-categoria/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c585-personal-docente-en-educacion-regular-segun-nivel-y-categoria/datapackage.yaml
  title: Contrato Frictionless Data Package de PERSONAL DOCENTE EN EDUCACIÓN REGULAR SEGÚN NIVEL Y CATEGORÍA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=585&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=585
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c585-personal-docente-en-educacion-regular-segun-nivel-y-categoria/datapackage.yaml
    sha256: 385ffddcd65cde51455c60f41723c415682f21855fa58b5b20527040a8e9d83c
  distributions:
  - path: /nodes/c585-personal-docente-en-educacion-regular-segun-nivel-y-categoria/data.csv
    sha256: 7111fec4c15ced0dc782f05ddcfd8a49279d575532173aac57c558715e2e52f0
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PERSONAL DOCENTE EN EDUCACIÓN REGULAR SEGÚN NIVEL Y CATEGORÍA

DEPARTAMENTO DE LA PAZ: PERSONAL DOCENTE EN EDUCACIÓN REGULAR SEGÚN NIVEL Y CATEGORÍA , 2010 - 2022 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `585` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Ministerio de Educación
- **Unidad de medida:** (En número de personas)
- **Última actualización SIT:** `2026-09-30T13:34:37.052Z`
- **Registros extraídos:** 48 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c585-personal-docente-en-educacion-regular-segun-nivel-y-categoria/datapackage.yaml) y [`data.csv`](../nodes/c585-personal-docente-en-educacion-regular-segun-nivel-y-categoria/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Solo se considera los datos de dependencia fiscal
- Nota 2: Para la gestión 2020 no publicaron datos oficiales del Ministerio de Educación
- (1) En la gestión 2013 se realiza el reordenamiento en la base de datos de docentes de acuerdo a la estructura definida en la Ley N°70 (primaria de 1° a 6° y secundaria de 1° a 6°)

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c585-personal-docente-en-educacion-regular-segun-nivel-y-categoria/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=585&o=c`, API `GET cuadro/585`).
