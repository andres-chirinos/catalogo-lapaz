---
type: Dataset
title: ASIGNACIÓN DE VALES DE GASOLINA ESPECIAL PARA UNIDADES DE LA POLICÍA BOLIVIANA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ASIGNACIÓN DE VALES DE GASOLINA ESPECIAL PARA UNIDADES
  DE LA POLICÍA BOLIVIANA, 2016 - 2020 ((En litros)). Fuente: Secretaría Municipal de Movilidad y Seguridad
  Ciudadana - Dirección de Seguridad Ciudadana - Unidad de Prevención Situacional.'
resource: /nodes/c460-asignacion-de-vales-de-gasolina-especial-para-unidades-de-la-policia-b/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c460-asignacion-de-vales-de-gasolina-especial-para-unidades-de-la-policia-b/datapackage.yaml
  title: Contrato Frictionless Data Package de ASIGNACIÓN DE VALES DE GASOLINA ESPECIAL PARA UNIDADES
    DE LA POLICÍA BOLIVIANA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=460&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=460
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c460-asignacion-de-vales-de-gasolina-especial-para-unidades-de-la-policia-b/datapackage.yaml
    sha256: 01703848a69dbff7f0ab44116805acc97555999f05b79f7b7bcb7d0b914eae40
  distributions:
  - path: /nodes/c460-asignacion-de-vales-de-gasolina-especial-para-unidades-de-la-policia-b/data.csv
    sha256: c0bfccf601fff66db78e907324f57d82f5a0573e70d00650a9d79b8c778da7d8
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2016-01-01'
      end: '2020-12-31'
---

# ASIGNACIÓN DE VALES DE GASOLINA ESPECIAL PARA UNIDADES DE LA POLICÍA BOLIVIANA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ASIGNACIÓN DE VALES DE GASOLINA ESPECIAL PARA UNIDADES DE LA POLICÍA BOLIVIANA, 2016 - 2020.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `460` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Movilidad y Seguridad Ciudadana - Dirección de Seguridad Ciudadana - Unidad de Prevención Situacional
- **Unidad de medida:** (En litros)
- **Última actualización SIT:** `2026-04-20T20:04:23.200Z`
- **Registros extraídos:** 192 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c460-asignacion-de-vales-de-gasolina-especial-para-unidades-de-la-policia-b/datapackage.yaml) y [`data.csv`](../nodes/c460-asignacion-de-vales-de-gasolina-especial-para-unidades-de-la-policia-b/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Para el 2020, incluye vales de combustible dotados a unidades militares y policiales para la prevención y control de la Pandemia por COVID-19, conforme a Decreto Supremo N°4200 de fecha 25 de marzo de 2020

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c460-asignacion-de-vales-de-gasolina-especial-para-unidades-de-la-policia-b/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=460&o=c`, API `GET cuadro/460`).
