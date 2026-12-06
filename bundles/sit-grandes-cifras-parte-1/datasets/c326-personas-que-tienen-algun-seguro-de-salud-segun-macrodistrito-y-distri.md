---
type: Dataset
title: PERSONAS QUE TIENEN ALGÚN SEGURO DE SALUD SEGÚN MACRODISTRITO Y DISTRITO
description: 'MUNICIPIO DE LA PAZ: PERSONAS QUE TIENEN ALGÚN SEGURO DE SALUD SEGÚN MACRODISTRITO Y DISTRITO,
  2018 ((En porcentaje)). Fuente: Secretaría Municipal de Planificación - Dirección de Investigación,
  Información y Estadísticas Municipales - Encuesta Municipal de Hogares, 2023.'
resource: /nodes/c326-personas-que-tienen-algun-seguro-de-salud-segun-macrodistrito-y-distri/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c326-personas-que-tienen-algun-seguro-de-salud-segun-macrodistrito-y-distri/datapackage.yaml
  title: Contrato Frictionless Data Package de PERSONAS QUE TIENEN ALGÚN SEGURO DE SALUD SEGÚN MACRODISTRITO
    Y DISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=326&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=326
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c326-personas-que-tienen-algun-seguro-de-salud-segun-macrodistrito-y-distri/datapackage.yaml
    sha256: 2e0cb85e98e97d2dc58c0a8d02d435c6c2e185a0710ab228b3924a2b1ddf6cfa
  distributions:
  - path: /nodes/c326-personas-que-tienen-algun-seguro-de-salud-segun-macrodistrito-y-distri/data.csv
    sha256: 1bcaf977e943bd8dc8e837117cbc3ace94e98d54228c44aff02ff8b53d5e55b9
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2023-01-01'
      end: '2023-12-31'
---

# PERSONAS QUE TIENEN ALGÚN SEGURO DE SALUD SEGÚN MACRODISTRITO Y DISTRITO

MUNICIPIO DE LA PAZ: PERSONAS QUE TIENEN ALGÚN SEGURO DE SALUD SEGÚN MACRODISTRITO Y DISTRITO, 2018.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `326` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Encuesta Municipal de Hogares, 2023
- **Unidad de medida:** (En porcentaje)
- **Última actualización SIT:** `2025-04-02T18:13:36.001Z`
- **Registros extraídos:** 66 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c326-personas-que-tienen-algun-seguro-de-salud-segun-macrodistrito-y-distri/datapackage.yaml) y [`data.csv`](../nodes/c326-personas-que-tienen-algun-seguro-de-salud-segun-macrodistrito-y-distri/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: La pregunta utilizada para este cuadro es ¿Seguro al que está afiliado?

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c326-personas-que-tienen-algun-seguro-de-salud-segun-macrodistrito-y-distri/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=326&o=c`, API `GET cuadro/326`).
