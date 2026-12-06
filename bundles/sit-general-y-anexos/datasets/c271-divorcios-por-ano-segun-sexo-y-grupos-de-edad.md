---
type: Dataset
title: DIVORCIOS POR AÑO SEGÚN SEXO Y GRUPOS DE EDAD
description: 'MUNICIPIO DE LA PAZ: DIVORCIOS POR AÑO SEGÚN SEXO Y GRUPOS DE EDAD, 2010 - 2021 (p) ((En
  número)). Fuente: Dirección Nacional de Servicio de Registro Cívico - Departamento de Tecnologías y
  Registro Cívico.'
resource: /nodes/c271-divorcios-por-ano-segun-sexo-y-grupos-de-edad/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c271-divorcios-por-ano-segun-sexo-y-grupos-de-edad/datapackage.yaml
  title: Contrato Frictionless Data Package de DIVORCIOS POR AÑO SEGÚN SEXO Y GRUPOS DE EDAD
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=271&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=271
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c271-divorcios-por-ano-segun-sexo-y-grupos-de-edad/datapackage.yaml
    sha256: 1922d60dbb660d30eb4274281f5a7f7e377ab0aa8a6d2235775d8b1965d3829b
  distributions:
  - path: /nodes/c271-divorcios-por-ano-segun-sexo-y-grupos-de-edad/data.csv
    sha256: f300f4e416db9f65200cb6fea3a15eaa596eb85a40777f3cee16ccf127ba8575
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# DIVORCIOS POR AÑO SEGÚN SEXO Y GRUPOS DE EDAD

MUNICIPIO DE LA PAZ: DIVORCIOS POR AÑO SEGÚN SEXO Y GRUPOS DE EDAD, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `271` (Capítulo 2: Información General)
- **Fuente institucional:** Dirección Nacional de Servicio de Registro Cívico - Departamento de Tecnologías y Registro Cívico
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-11-10T22:41:33.166Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c271-divorcios-por-ano-segun-sexo-y-grupos-de-edad/datapackage.yaml) y [`data.csv`](../nodes/c271-divorcios-por-ano-segun-sexo-y-grupos-de-edad/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Elaborado con la Base de Datos de Registro Civil
- Nota 2: La información remitida contempla los tipos de divorcio: Divorcio notarial, Divorcio judicial, y Anulación

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c271-divorcios-por-ano-segun-sexo-y-grupos-de-edad/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=271&o=c`, API `GET cuadro/271`).
