---
type: Dataset
title: INSTRUMENTOS DE ADMINISTRACION TERRITORIAL SEGÚN TIPOLOGIA (PLANIMETRIAS, PLANES DE INTERVENCION
  VIAL, PLANO DE DIVISION Y PARTICIÓN, etc)
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INSTRUMENTOS DE ADMINISTRACION TERRITORIAL SEGÚN
  TIPOLOGIA (PLANIMETRIAS, PLANES DE INTERVENCION VIAL, PLANO DE DIVISION Y PARTICIÓN, etc) ((En número
  de instrumentos de administración)). Fuente: Secretaría Municipal de Planificación - Dirección de Desarrollo
  y Administración Territorial.'
resource: /nodes/c620-instrumentos-de-administracion-territorial-segun-tipologia-planimetria/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c620-instrumentos-de-administracion-territorial-segun-tipologia-planimetria/datapackage.yaml
  title: Contrato Frictionless Data Package de INSTRUMENTOS DE ADMINISTRACION TERRITORIAL SEGÚN TIPOLOGIA
    (PLANIMETRIAS, PLANES DE INTERVENCION VIAL, PLANO DE DIVISION Y PARTICIÓN, etc)
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=620&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=620
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c620-instrumentos-de-administracion-territorial-segun-tipologia-planimetria/datapackage.yaml
    sha256: cf077507d22081d65e26e425c368f7a38d338dfb35cecebb54b97ee18e7c3f0b
  distributions:
  - path: /nodes/c620-instrumentos-de-administracion-territorial-segun-tipologia-planimetria/data.csv
    sha256: 4efaa8d8f6604c54822d18fd3f903cbb035880e2f0d7dc44d242f4085efb91fc
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INSTRUMENTOS DE ADMINISTRACION TERRITORIAL SEGÚN TIPOLOGIA (PLANIMETRIAS, PLANES DE INTERVENCION VIAL, PLANO DE DIVISION Y PARTICIÓN, etc)

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INSTRUMENTOS DE ADMINISTRACION TERRITORIAL SEGÚN TIPOLOGIA (PLANIMETRIAS, PLANES DE INTERVENCION VIAL, PLANO DE DIVISION Y PARTICIÓN, etc).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `620` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Desarrollo y Administración Territorial
- **Unidad de medida:** (En número de instrumentos de administración)
- **Última actualización SIT:** `2026-04-06T19:19:25.827Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c620-instrumentos-de-administracion-territorial-segun-tipologia-planimetria/datapackage.yaml) y [`data.csv`](../nodes/c620-instrumentos-de-administracion-territorial-segun-tipologia-planimetria/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c620-instrumentos-de-administracion-territorial-segun-tipologia-planimetria/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=620&o=c`, API `GET cuadro/620`).
