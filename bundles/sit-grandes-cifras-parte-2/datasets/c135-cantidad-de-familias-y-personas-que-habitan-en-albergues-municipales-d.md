---
type: Dataset
title: CANTIDAD DE FAMILIAS Y PERSONAS QUE HABITAN EN ALBERGUES MUNICIPALES DE EMERGENCIA, POR MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NÚMERO DE FAMILIAS Y PERSONAS QUE HABITAN EN ALBERGUES
  MUNICIPALES DE EMERGENCIA, POR MACRODISTRITO, 2011 - 2021 (p) ((En número de familias y personas)).
  Fuente: Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral -Unidad de
  Defensoría Municipal.'
resource: /nodes/c135-cantidad-de-familias-y-personas-que-habitan-en-albergues-municipales-d/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c135-cantidad-de-familias-y-personas-que-habitan-en-albergues-municipales-d/datapackage.yaml
  title: Contrato Frictionless Data Package de CANTIDAD DE FAMILIAS Y PERSONAS QUE HABITAN EN ALBERGUES
    MUNICIPALES DE EMERGENCIA, POR MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=135&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=135
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c135-cantidad-de-familias-y-personas-que-habitan-en-albergues-municipales-d/datapackage.yaml
    sha256: b1814444aeec9d6c5afec0b8a230cc5aa5fbe20459703ae5b4a96b7325a49db7
  distributions:
  - path: /nodes/c135-cantidad-de-familias-y-personas-que-habitan-en-albergues-municipales-d/data.csv
    sha256: 51c61aabc6c06853e5f18d7c671a2b951bfd8ec412b7a6ebe7c30d481ce7ec3f
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2011-01-01'
      end: '2025-12-31'
---

# CANTIDAD DE FAMILIAS Y PERSONAS QUE HABITAN EN ALBERGUES MUNICIPALES DE EMERGENCIA, POR MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NÚMERO DE FAMILIAS Y PERSONAS QUE HABITAN EN ALBERGUES MUNICIPALES DE EMERGENCIA, POR MACRODISTRITO, 2011 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `135` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral -Unidad de Defensoría Municipal
- **Unidad de medida:** (En número de familias y personas)
- **Última actualización SIT:** `2026-11-13T15:20:57.225Z`
- **Registros extraídos:** 780 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c135-cantidad-de-familias-y-personas-que-habitan-en-albergues-municipales-d/datapackage.yaml) y [`data.csv`](../nodes/c135-cantidad-de-familias-y-personas-que-habitan-en-albergues-municipales-d/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Los albergues de emergencia fueron aperturados para el evento denominado "Mega deslizamiento" y cerraron sus puertas en las gestión 2015 a excepción de Zenobio López I y Huano Huanuni donde aún viven familias damnificadas de distintos eventos

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c135-cantidad-de-familias-y-personas-que-habitan-en-albergues-municipales-d/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=135&o=c`, API `GET cuadro/135`).
