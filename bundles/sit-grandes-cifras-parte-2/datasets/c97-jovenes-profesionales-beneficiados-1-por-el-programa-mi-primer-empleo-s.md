---
type: Dataset
title: JÓVENES PROFESIONALES BENEFICIADOS (1) POR EL PROGRAMA "MI PRIMER EMPLEO" SEGÚN SEXO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: JÓVENES PROFESIONALES BENEFICIADOS (1) POR EL PROGRAMA
  "MI PRIMER EMPLEO" SEGÚN SEXO, 2011 - 2021 (p) ((En número)). Fuente: Secretaria Municipal de Desarrollo
  Humano -Dirección de Atención Social Integral –Instituto de la Juventud.'
resource: /nodes/c97-jovenes-profesionales-beneficiados-1-por-el-programa-mi-primer-empleo-s/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c97-jovenes-profesionales-beneficiados-1-por-el-programa-mi-primer-empleo-s/datapackage.yaml
  title: Contrato Frictionless Data Package de JÓVENES PROFESIONALES BENEFICIADOS (1) POR EL PROGRAMA
    "MI PRIMER EMPLEO" SEGÚN SEXO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=97&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=97
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c97-jovenes-profesionales-beneficiados-1-por-el-programa-mi-primer-empleo-s/datapackage.yaml
    sha256: d1a93ded8bf133e1ee20a343e966d19ed7e1817377dfc2745be56acd42e1179e
  distributions:
  - path: /nodes/c97-jovenes-profesionales-beneficiados-1-por-el-programa-mi-primer-empleo-s/data.csv
    sha256: a2c75374fdfe51649c9cfa189522e458babcf2a95a42eec18abf4d28b64687f0
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2011-01-01'
      end: '2021-12-31'
---

# JÓVENES PROFESIONALES BENEFICIADOS (1) POR EL PROGRAMA "MI PRIMER EMPLEO" SEGÚN SEXO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: JÓVENES PROFESIONALES BENEFICIADOS (1) POR EL PROGRAMA "MI PRIMER EMPLEO" SEGÚN SEXO, 2011 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `97` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral –Instituto de la Juventud
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-10T15:34:32.244Z`
- **Registros extraídos:** 20 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c97-jovenes-profesionales-beneficiados-1-por-el-programa-mi-primer-empleo-s/datapackage.yaml) y [`data.csv`](../nodes/c97-jovenes-profesionales-beneficiados-1-por-el-programa-mi-primer-empleo-s/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: En la gestión 2021 el Programa Mi Primer Empleo se suspendió debido a los efectos de la post pandemia por COVID-19
- Nota 2: El Programa Mi Primer Empleo ya no esta vigente debido a que la financiamiento o la partida presupuestaria ya no lo percibe el GAMLP (GESTIONES 2021 - 2022)
- Nota 3: Desde la gestión 2021 el programa Mi Primer Empleo y fue absorbido como proyecto por el Ministerio de Trabajo
- (1) Los datos expresados en la tabla incluyen información de jóvenes beneficiados con el Programa "Mi Primer Empleo como un Derecho" a partir de la gestión 2012
- (2) El Programa Mi Primer empleo fue suspendido en el año 2020. Los datos que se reportan 2020 pertenecen a los jóvenes insertados en instituciones privadas con la Beca Oportunidad, programa ejecutado en Convenio con Save The Children

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c97-jovenes-profesionales-beneficiados-1-por-el-programa-mi-primer-empleo-s/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=97&o=c`, API `GET cuadro/97`).
