---
type: Dataset
title: TAREAS EN EL MARCO DE LA COMPETENCIAS MUNICIPALES REALIZADAS POR LA GUARDIA MUNICIPAL
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: TAREAS EN EL MARCO DE LA COMPETENCIAS MUNICIPALES
  REALIZADAS POR LA GUARDIA MUNICIPAL, 2015 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de
  Movilidad y Seguridad Ciudadana - Unidad de la Guardia Municipal.'
resource: /nodes/c471-tareas-en-el-marco-de-la-competencias-municipales-realizadas-por-la-gu/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c471-tareas-en-el-marco-de-la-competencias-municipales-realizadas-por-la-gu/datapackage.yaml
  title: Contrato Frictionless Data Package de TAREAS EN EL MARCO DE LA COMPETENCIAS MUNICIPALES REALIZADAS
    POR LA GUARDIA MUNICIPAL
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=471&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=471
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c471-tareas-en-el-marco-de-la-competencias-municipales-realizadas-por-la-gu/datapackage.yaml
    sha256: 324118420129122357a952c971a0b93434264f8bf76e8046db4d2fe82fa931ad
  distributions:
  - path: /nodes/c471-tareas-en-el-marco-de-la-competencias-municipales-realizadas-por-la-gu/data.csv
    sha256: fef86c005cecd23ec8ca3584bc134aa866069794e80796d6a54bca83316a364e
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2015-01-01'
      end: '2025-12-31'
---

# TAREAS EN EL MARCO DE LA COMPETENCIAS MUNICIPALES REALIZADAS POR LA GUARDIA MUNICIPAL

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: TAREAS EN EL MARCO DE LA COMPETENCIAS MUNICIPALES REALIZADAS POR LA GUARDIA MUNICIPAL, 2015 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `471` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Movilidad y Seguridad Ciudadana - Unidad de la Guardia Municipal
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-11-10T20:15:44.875Z`
- **Registros extraídos:** 110 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c471-tareas-en-el-marco-de-la-competencias-municipales-realizadas-por-la-gu/datapackage.yaml) y [`data.csv`](../nodes/c471-tareas-en-el-marco-de-la-competencias-municipales-realizadas-por-la-gu/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: La Guardia Municipal realiza tareas de carácter preventivo y disuasivo con el fin de atender los requerimientos de la población en el marco de las competencias municipales
- (1) Dentro de la actividad "Persuasión a bebedores consuetudinarios = 26.176" viene de la suma de las siguientes dos tareas: la 1ra, “Persuasión para precautelar el ornato público de personas consumiendo bebidas alcohólicas” = 18.696 y la 2da “persuasión para precautelar el ornato público de bebedores consuetudinarios consumiendo bebidas alcohólicas” = 7651; la diferencia está en que en la primera se refiere a personas ocasionales consumiendo bebidas alcohólicas y la segunda habla de bebedores consuetudinarios.

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c471-tareas-en-el-marco-de-la-competencias-municipales-realizadas-por-la-gu/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=471&o=c`, API `GET cuadro/471`).
