---
type: Dataset
title: ESTUDIANTES MATRICULADOS DE OTROS DEPARTAMENTOS EN LA UNIVERSIDAD MAYOR DE SAN ANDRÉS SEGÚN FACULTADES
description: 'MUNICIPIO DE LA PAZ: ESTUDIANTES MATRICULADOS DE OTROS DEPARTAMENTOS EN LA UNIVERSIDAD MAYOR
  DE SAN ANDRÉS SEGÚN FACULTADES, 2012 - 2021 (p) ((En número)). Fuente: Universidad Mayor de San Andrés
  - División de Sistemas de Información y Estadística.'
resource: /nodes/c241-estudiantes-matriculados-de-otros-departamentos-en-la-universidad-mayo/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c241-estudiantes-matriculados-de-otros-departamentos-en-la-universidad-mayo/datapackage.yaml
  title: Contrato Frictionless Data Package de ESTUDIANTES MATRICULADOS DE OTROS DEPARTAMENTOS EN LA UNIVERSIDAD
    MAYOR DE SAN ANDRÉS SEGÚN FACULTADES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=241&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=241
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c241-estudiantes-matriculados-de-otros-departamentos-en-la-universidad-mayo/datapackage.yaml
    sha256: c166842c77a59016cf63a384eadec701b3ffdaa5e9427400d81bb3cfd9105e3f
  distributions:
  - path: /nodes/c241-estudiantes-matriculados-de-otros-departamentos-en-la-universidad-mayo/data.csv
    sha256: 9a0b36433abad08c4ce26fa059f4afa9a2a6de38533ef09c50a276fa381eabf0
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2012-01-01'
      end: '2021-12-31'
---

# ESTUDIANTES MATRICULADOS DE OTROS DEPARTAMENTOS EN LA UNIVERSIDAD MAYOR DE SAN ANDRÉS SEGÚN FACULTADES

MUNICIPIO DE LA PAZ: ESTUDIANTES MATRICULADOS DE OTROS DEPARTAMENTOS EN LA UNIVERSIDAD MAYOR DE SAN ANDRÉS SEGÚN FACULTADES, 2012 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `241` (Capítulo 2: Información General)
- **Fuente institucional:** Universidad Mayor de San Andrés - División de Sistemas de Información y Estadística
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-21T14:45:50.629Z`
- **Registros extraídos:** 182 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c241-estudiantes-matriculados-de-otros-departamentos-en-la-universidad-mayo/datapackage.yaml) y [`data.csv`](../nodes/c241-estudiantes-matriculados-de-otros-departamentos-en-la-universidad-mayo/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) La facultad de Agronomía no tiene reportes de estudiantes de Pando y Tarija matriculados para la gestión 2015

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c241-estudiantes-matriculados-de-otros-departamentos-en-la-universidad-mayo/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=241&o=c`, API `GET cuadro/241`).
