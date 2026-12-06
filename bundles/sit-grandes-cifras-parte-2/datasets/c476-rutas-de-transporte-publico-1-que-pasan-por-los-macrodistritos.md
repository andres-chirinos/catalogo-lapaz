---
type: Dataset
title: RUTAS DE TRANSPORTE PÚBLICO (1) QUE PASAN POR LOS MACRODISTRITOS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RUTAS DE TRANSPORTE PÚBLICO (1) QUE PASAN POR LOS
  MACRODISTRITOS, 2015 - 2021 (p) ((En número de rutas)). Fuente: Secretaría Municipal de Movilidad y
  Seguridad Ciudadana - Dirección de Planificación y Regulación de la Movilidad.'
resource: /nodes/c476-rutas-de-transporte-publico-1-que-pasan-por-los-macrodistritos/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c476-rutas-de-transporte-publico-1-que-pasan-por-los-macrodistritos/datapackage.yaml
  title: Contrato Frictionless Data Package de RUTAS DE TRANSPORTE PÚBLICO (1) QUE PASAN POR LOS MACRODISTRITOS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=476&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=476
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c476-rutas-de-transporte-publico-1-que-pasan-por-los-macrodistritos/datapackage.yaml
    sha256: e4db2ea338a8dec11c0f7fe2ef824a6fcebcbbbc27db93c6c1f7c2cc6af5a92a
  distributions:
  - path: /nodes/c476-rutas-de-transporte-publico-1-que-pasan-por-los-macrodistritos/data.csv
    sha256: 833a8157ae5de64608bfd22ccad0952e83bb2991b32af6972a5c3a82f010fba5
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2015-01-01'
      end: '2025-12-31'
---

# RUTAS DE TRANSPORTE PÚBLICO (1) QUE PASAN POR LOS MACRODISTRITOS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RUTAS DE TRANSPORTE PÚBLICO (1) QUE PASAN POR LOS MACRODISTRITOS, 2015 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `476` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Movilidad y Seguridad Ciudadana - Dirección de Planificación y Regulación de la Movilidad
- **Unidad de medida:** (En número de rutas)
- **Última actualización SIT:** `2026-09-11T20:58:00.196Z`
- **Registros extraídos:** 77 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c476-rutas-de-transporte-publico-1-que-pasan-por-los-macrodistritos/datapackage.yaml) y [`data.csv`](../nodes/c476-rutas-de-transporte-publico-1-que-pasan-por-los-macrodistritos/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: El cuadro hace referencia al número de rutas del transporte público que pasan por cada Macrodistrito
- Nota 2: Una ruta de transporte público puede pasar por uno o varios macrodistritos
- Nota 3: Estas rutas de transporte público no incluyen las rutas del Pumakatari ni las del Teleférico
- (1) Datos 2015 en base a la OM109/2010
- (2) Datos 2016 - 2017 en base a la LAM 168-174/2016
- (3) Datos 2018 en base a: RA SMM Nº 247 a 275/2018 del 31de julio de 2018, RA SMM Nº 383 a 387/2018 del 3 de octubre de 2018, RA SMM Nº 468 a 475/2018 del 24 de octubre de 2018; y RA SMM Nº 518/2018 del 21 de Noviembre de 2018
- (4) Datos 2019 en base a la LAM 168-174/2016
- (5) Datos a partir de 2021 en base a LAM Nº 457

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c476-rutas-de-transporte-publico-1-que-pasan-por-los-macrodistritos/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=476&o=c`, API `GET cuadro/476`).
