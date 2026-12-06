---
type: Dataset
title: ASIGNACIÓN DE VALES DE DIÉSEL OÍL PARA UNIDADES DE LA POLICÍA BOLIVIANA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ASIGNACIÓN DE VALES DE DIÉSEL OÍL PARA UNIDADES DE
  LA POLICÍA BOLIVIANA, 2016 - 2020 ((En litros)). Fuente: Secretaría Municipal de Movilidad y Seguridad
  Ciudadana - Dirección de Seguridad Ciudadana.'
resource: /nodes/c461-asignacion-de-vales-de-diesel-oil-para-unidades-de-la-policia-bolivian/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c461-asignacion-de-vales-de-diesel-oil-para-unidades-de-la-policia-bolivian/datapackage.yaml
  title: Contrato Frictionless Data Package de ASIGNACIÓN DE VALES DE DIÉSEL OÍL PARA UNIDADES DE LA POLICÍA
    BOLIVIANA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=461&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=461
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c461-asignacion-de-vales-de-diesel-oil-para-unidades-de-la-policia-bolivian/datapackage.yaml
    sha256: 285fbec426eb5ed3aca346283fcf6f9e425952dfd1b232cfeaeb438af20b7a8f
  distributions:
  - path: /nodes/c461-asignacion-de-vales-de-diesel-oil-para-unidades-de-la-policia-bolivian/data.csv
    sha256: 80d478d07aa7460a77421de111b99007250836b097cfb90cc50ac11471e34281
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2016-01-01'
      end: '2020-12-31'
---

# ASIGNACIÓN DE VALES DE DIÉSEL OÍL PARA UNIDADES DE LA POLICÍA BOLIVIANA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ASIGNACIÓN DE VALES DE DIÉSEL OÍL PARA UNIDADES DE LA POLICÍA BOLIVIANA, 2016 - 2020.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `461` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Movilidad y Seguridad Ciudadana - Dirección de Seguridad Ciudadana
- **Unidad de medida:** (En litros)
- **Última actualización SIT:** `2026-04-29T18:44:13.006Z`
- **Registros extraídos:** 24 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c461-asignacion-de-vales-de-diesel-oil-para-unidades-de-la-policia-bolivian/datapackage.yaml) y [`data.csv`](../nodes/c461-asignacion-de-vales-de-diesel-oil-para-unidades-de-la-policia-bolivian/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Durante la gestión 2018 no se asignó vales de diésel oíl a la EPI Chasquipampa, toda vez que el bus se encontraba en mantenimiento
- (2) Para el 2020, incluye vales de combustible dotados a unidades militares para el control y prevención de la pandemia por COVID-19, conforme a Decreto Supremo N°4200 de fecha 25 de marzo de 2020

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c461-asignacion-de-vales-de-diesel-oil-para-unidades-de-la-policia-bolivian/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=461&o=c`, API `GET cuadro/461`).
