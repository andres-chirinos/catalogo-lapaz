---
type: Dataset
title: PERSONAS CAPACITADAS EN TEMAS AMBIENTALES SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PERSONAS CAPACITADAS EN TEMAS AMBIENTALES SEGÚN MACRODISTRITO,
  2010 - 2021 (p) ((En número)). Fuente: Autoridad Ambiental Municipal.'
resource: /nodes/c486-personas-capacitadas-en-temas-ambientales-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c486-personas-capacitadas-en-temas-ambientales-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de PERSONAS CAPACITADAS EN TEMAS AMBIENTALES SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=486&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=486
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c486-personas-capacitadas-en-temas-ambientales-segun-macrodistrito/datapackage.yaml
    sha256: 3ba91384ba4fb040dae7f1c2695ce4ba962c53afed29d62cf6b737628205543e
  distributions:
  - path: /nodes/c486-personas-capacitadas-en-temas-ambientales-segun-macrodistrito/data.csv
    sha256: b8c425a199eba83d3ec82af5f5f4f7134f7cd36c14cabe519fa692a532e56d51
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PERSONAS CAPACITADAS EN TEMAS AMBIENTALES SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PERSONAS CAPACITADAS EN TEMAS AMBIENTALES SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `486` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Autoridad Ambiental Municipal
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-11T19:47:48.762Z`
- **Registros extraídos:** 144 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c486-personas-capacitadas-en-temas-ambientales-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c486-personas-capacitadas-en-temas-ambientales-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: En la gestión 2020, debido a la emergencia sanitaria, no se contó con muchas actividades de capacitación sobre la temática ambiental
- (1) Durante la gestión 2011 fue creado el Voluntariado Ambiental, el mismo que es dependiente de la Dirección de Gestión Ambiental. Inició sus actividades el mes de septiembre

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c486-personas-capacitadas-en-temas-ambientales-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=486&o=c`, API `GET cuadro/486`).
