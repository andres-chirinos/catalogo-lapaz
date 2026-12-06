---
type: Dataset
title: PARTICIPANTES EN ACTIVIDADES Y PROGRAMAS ESPECIALES EN MUSEOS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PARTICIPANTES EN ACTIVIDADES Y PROGRAMAS ESPECIALES
  EN MUSEOS, 2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Culturas - Dirección de Espacios
  Culturales y Formación Cultural.'
resource: /nodes/c415-participantes-en-actividades-y-programas-especiales-en-museos/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c415-participantes-en-actividades-y-programas-especiales-en-museos/datapackage.yaml
  title: Contrato Frictionless Data Package de PARTICIPANTES EN ACTIVIDADES Y PROGRAMAS ESPECIALES EN
    MUSEOS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=415&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=415
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c415-participantes-en-actividades-y-programas-especiales-en-museos/datapackage.yaml
    sha256: 0854a7ab2377c324adbd1751f6f699e2583c1430f09995d4b1eac8aad296d1cd
  distributions:
  - path: /nodes/c415-participantes-en-actividades-y-programas-especiales-en-museos/data.csv
    sha256: b5da2b50e9795f9479cc6d42af55a38ab195f6ff78b2e88c46443737449c1fb9
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PARTICIPANTES EN ACTIVIDADES Y PROGRAMAS ESPECIALES EN MUSEOS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PARTICIPANTES EN ACTIVIDADES Y PROGRAMAS ESPECIALES EN MUSEOS, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `415` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Culturas - Dirección de Espacios Culturales y Formación Cultural
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-11T19:40:26.942Z`
- **Registros extraídos:** 144 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c415-participantes-en-actividades-y-programas-especiales-en-museos/datapackage.yaml) y [`data.csv`](../nodes/c415-participantes-en-actividades-y-programas-especiales-en-museos/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) En la Larga Noche de Museos estan incluidos el Pipiripi, la Casa de la Cultura y la sala Cecilio Guzmán de Rojas
- (2) En la Noche Blanca solo estuvieron abiertos los Museos: Costumbrista "Juan de Vargas", Casa de Murillo y Tambo Quirquincho Se recomienda modificar ya no hay esa actividad
- (3) La Noche del Cementerio no es organizada por la unidad correspondiente a Museos
- (4) El Total del 2021 y 2022 refleja la cantidad de visitantes libres que no pagan y participan en actividades especiales y eventos masivos organizados por Museos (Museos, EIMF Pipiripi y Salas de Exposiciones Temporales)
- (5) A partir de la gestión 2023 se incorpora como nueva actividad la Noche Iberoamericana de museos

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c415-participantes-en-actividades-y-programas-especiales-en-museos/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=415&o=c`, API `GET cuadro/415`).
