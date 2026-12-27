---
type: Dataset
title: JÓVENES QUE PARTICIPARON EN ACTIVIDADES MASIVAS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: JÓVENES QUE PARTICIPARON EN ACTIVIDADES MASIVAS,
  2017 - 2021 (p) ((En número de personas)). Fuente: Secretaria Municipal de Desarrollo Humano -Dirección
  de Atención Social Integral –Instituto de la Juventud.'
resource: /nodes/c106-jovenes-que-participaron-en-actividades-masivas/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c106-jovenes-que-participaron-en-actividades-masivas/datapackage.yaml
  title: Contrato Frictionless Data Package de JÓVENES QUE PARTICIPARON EN ACTIVIDADES MASIVAS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=106&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=106
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c106-jovenes-que-participaron-en-actividades-masivas/datapackage.yaml
    sha256: 8fd08b1ed818cd2e2fa6bd2e2ee5fc121164fe1f11501014bf6f670b1bc937e5
  distributions:
  - path: /nodes/c106-jovenes-que-participaron-en-actividades-masivas/data.csv
    sha256: 9cc9ad0485083d976318c4f05eb6890605bf5a15ed2969fede62db88dd0b26f9
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# JÓVENES QUE PARTICIPARON EN ACTIVIDADES MASIVAS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: JÓVENES QUE PARTICIPARON EN ACTIVIDADES MASIVAS, 2017 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `106` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral –Instituto de la Juventud
- **Unidad de medida:** (En número de personas)
- **Última actualización SIT:** `2026-10-07T15:20:59.244Z`
- **Registros extraídos:** 221 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c106-jovenes-que-participaron-en-actividades-masivas/datapackage.yaml) y [`data.csv`](../nodes/c106-jovenes-que-participaron-en-actividades-masivas/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Por la diversidad de actividades realizadas en cada gestión para actividades en gestiones posteriores revisar el cuadro 3.06.03.01.12
- (1) La gestión 2010, estas actividades se desarrollaron entre los meses de Junio a Diciembre
- (2) Actividades realizadas por el descanso pedagógico de invierno y de verano
- (3) Se desarrolla cada dos años, de acuerdo al Reglamento del Consejo Municipal de la Juventud
- (4) El año 2018 el trabajo se centró en la reglamentación de la Ley de Juventudes
- (5) El año 2019 el Instituto de la Juventud empezó a participar de eventos internacionales como Mercociudades

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c106-jovenes-que-participaron-en-actividades-masivas/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=106&o=c`, API `GET cuadro/106`).
