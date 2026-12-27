---
type: Dataset
title: INCORPORACIÓN DE PERSONAS POSTALFABETIZADAS SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INCORPORACIÓN DE PERSONAS POSTALFABETIZADAS SEGÚN
  MACRODISTRITO, 2010 - 2016 ((En número)). Fuente: Secretaría Municipal de Educación y Desarrollo Social
  - Dirección de Educación.'
resource: /nodes/c317-incorporacion-de-personas-postalfabetizadas-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c317-incorporacion-de-personas-postalfabetizadas-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de INCORPORACIÓN DE PERSONAS POSTALFABETIZADAS SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=317&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=317
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c317-incorporacion-de-personas-postalfabetizadas-segun-macrodistrito/datapackage.yaml
    sha256: e95f18a5eb7512ef6fa103d125268b4a75e850dd29570544f0aa623970385598
  distributions:
  - path: /nodes/c317-incorporacion-de-personas-postalfabetizadas-segun-macrodistrito/data.csv
    sha256: 3893494deeeec8da8835e8b8df5863d8d55a6b8807c6980895a295024c6f5b87
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2016-12-31'
---

# INCORPORACIÓN DE PERSONAS POSTALFABETIZADAS SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INCORPORACIÓN DE PERSONAS POSTALFABETIZADAS SEGÚN MACRODISTRITO, 2010 - 2016.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `317` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Educación y Desarrollo Social - Dirección de Educación
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2023-07-12T15:37:51.117Z`
- **Registros extraídos:** 63 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c317-incorporacion-de-personas-postalfabetizadas-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c317-incorporacion-de-personas-postalfabetizadas-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Este proyecto se implementó hasta la gestión 2016
- Nota 2: El 2010 se realiza la alfabetización de 2.608 personas adicionales (postalfabetizados) superando de esta manera la meta fijada en un 7%

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c317-incorporacion-de-personas-postalfabetizadas-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=317&o=c`, API `GET cuadro/317`).
