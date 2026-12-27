---
type: Dataset
title: RESULTADOS DE SEGUIMIENTO ACADÉMICO DE LA ESCUELA TALLER LA PAZ
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RESULTADOS DE SEGUIMIENTO ACADÉMICO DE LA ESCUELA
  TALLER LA PAZ, 2009 - 2021 (p) ((En número de intervenciones)). Fuente: Secretaría Municipal de Culturas
  - Dirección de Formación Cultural y Fomento a la Ciudadanía.'
resource: /nodes/c426-resultados-de-seguimiento-academico-de-la-escuela-taller-la-paz/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c426-resultados-de-seguimiento-academico-de-la-escuela-taller-la-paz/datapackage.yaml
  title: Contrato Frictionless Data Package de RESULTADOS DE SEGUIMIENTO ACADÉMICO DE LA ESCUELA TALLER
    LA PAZ
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=426&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=426
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c426-resultados-de-seguimiento-academico-de-la-escuela-taller-la-paz/datapackage.yaml
    sha256: 3e680f926338f99f5f72dac0fe28f2799d209e7de25177c334beed6c6e4f9e22
  distributions:
  - path: /nodes/c426-resultados-de-seguimiento-academico-de-la-escuela-taller-la-paz/data.csv
    sha256: 3ce3409a68adee7c64d5bd86252a631233c04517313a9912fd3997b65dd254c3
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2009-01-01'
      end: '2025-12-31'
---

# RESULTADOS DE SEGUIMIENTO ACADÉMICO DE LA ESCUELA TALLER LA PAZ

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RESULTADOS DE SEGUIMIENTO ACADÉMICO DE LA ESCUELA TALLER LA PAZ, 2009 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `426` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Culturas - Dirección de Formación Cultural y Fomento a la Ciudadanía
- **Unidad de medida:** (En número de intervenciones)
- **Última actualización SIT:** `2026-09-10T14:11:57.466Z`
- **Registros extraídos:** 156 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c426-resultados-de-seguimiento-academico-de-la-escuela-taller-la-paz/datapackage.yaml) y [`data.csv`](../nodes/c426-resultados-de-seguimiento-academico-de-la-escuela-taller-la-paz/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: La gestión académica es de dos años, la primera gestión de mayo de 2009 a abril 2011, la segunda de mayo 2011 a marzo 2013, la tercera gestión de abril 2013 a diciembre 2014 y la cuarta gestión de marzo del 2015 a diciembre del 2016; la quinta versión 2016 a 2017, a partir del año 2018 se admiten nuevos alumnos y se gradúan cada año
- (1) Fueron matriculados un total de 58 estudiantes entre antiguos y nuevos, antes del inicio de la pandemia (fines de febrero), se suspendieron las clases desde el 16 de marzo
- (2) Por la pandemia solo se han desarrollado clases semipresenciales desde el 21 de septiembre al 30 de noviembre, el resto de los matriculados fueron postergados para la gestión 2021
- (3) De los estudiantes que estaban dispuestos a desarrollar las clases semipresenciales se les postergó para la gestión 2021, por lo que no hubo deserción
- (4) Debido a la pandemia y suspensión de actividades académicas normales según normativa del Ministerio de Educación, se postergó las defensas de los estudiantes para abril y graduarse el mismo mes del 2021
- s.d. Sin datos.

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c426-resultados-de-seguimiento-academico-de-la-escuela-taller-la-paz/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=426&o=c`, API `GET cuadro/426`).
