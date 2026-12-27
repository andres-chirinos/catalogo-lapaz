---
type: Dataset
title: JÓVENES PROFESIONALES BENEFICIADOS POR EL PROGRAMA "MI PRIMER EMPLEO" (1) SEGÚN UNIVERSIDAD
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: JÓVENES PROFESIONALES BENEFICIADOS POR EL PROGRAMA
  "MI PRIMER EMPLEO" (1) SEGÚN UNIVERSIDAD, 2012 - 2021 (p) ((En número)). Fuente: Secretaria Municipal
  de Desarrollo Humano -Dirección de Atención Social Integral –Instituto de la Juventud.'
resource: /nodes/c99-jovenes-profesionales-beneficiados-por-el-programa-mi-primer-empleo-1-s/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c99-jovenes-profesionales-beneficiados-por-el-programa-mi-primer-empleo-1-s/datapackage.yaml
  title: Contrato Frictionless Data Package de JÓVENES PROFESIONALES BENEFICIADOS POR EL PROGRAMA "MI
    PRIMER EMPLEO" (1) SEGÚN UNIVERSIDAD
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=99&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=99
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c99-jovenes-profesionales-beneficiados-por-el-programa-mi-primer-empleo-1-s/datapackage.yaml
    sha256: 3da055db799f34b1901a14d529c5b0d13c983c8eb8e976b1e8ee1a98696f65b9
  distributions:
  - path: /nodes/c99-jovenes-profesionales-beneficiados-por-el-programa-mi-primer-empleo-1-s/data.csv
    sha256: 7283bb192c822d66ca27675e2181354b74438b26a2cdd94ea917f30c173c6a8e
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2012-01-01'
      end: '2019-12-31'
---

# JÓVENES PROFESIONALES BENEFICIADOS POR EL PROGRAMA "MI PRIMER EMPLEO" (1) SEGÚN UNIVERSIDAD

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: JÓVENES PROFESIONALES BENEFICIADOS POR EL PROGRAMA "MI PRIMER EMPLEO" (1) SEGÚN UNIVERSIDAD, 2012 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `99` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral –Instituto de la Juventud
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-10T15:35:56.378Z`
- **Registros extraídos:** 16 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c99-jovenes-profesionales-beneficiados-por-el-programa-mi-primer-empleo-1-s/datapackage.yaml) y [`data.csv`](../nodes/c99-jovenes-profesionales-beneficiados-por-el-programa-mi-primer-empleo-1-s/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Programa que facilita la contratación de jóvenes recién egresados o titulados para trabajar en el Gobierno Autónomo Municipal de La Paz
- Nota 2: Desde la gestión 2021 el programa Mi Primer Empleo y fue absorbido como proyecto por el Ministerio de Trabajo
- (1) Los datos expresados en la tabla incluyen información de jóvenes beneficiados con el Programa ¨Mi Primer Empleo como un Derecho¨ a partir de la gestión 2012
- (2) El año 2020 se suspendió el programa Mi Primer Empleo debido a la imposibilidad de su continuidad durante la pandemia por COVID-19
- s.d.: Sin dato

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c99-jovenes-profesionales-beneficiados-por-el-programa-mi-primer-empleo-1-s/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=99&o=c`, API `GET cuadro/99`).
