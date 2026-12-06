---
type: Dataset
title: INTERVENCIONES Y TAREAS DE APOYO A INSPECCIONES EN LOS OPERATIVOS DE CONTROL A ESTABLECIMIENTOS
  DE EXPENDIO DE BEBIDAS ALCOHÓLICAS Y ALIMENTOS POR PARTE DE LA GUARDIA MUNICIPAL
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INTERVENCIONES Y TAREAS DE APOYO A INSPECCIONES EN
  LOS OPERATIVOS DE CONTROL A ESTABLECIMIENTOS DE EXPENDIO DE BEBIDAS ALCOHÓLICAS Y ALIMENTOS DE PARTE
  DE LA GUARDIA MUNICIPAL, 2015 - 2021 (1) (p) ((En número)). Fuente: Secretaría Municipal de Seguridad
  Ciudadana - Unidad de la Guardia Municipal.'
resource: /nodes/c473-intervenciones-y-tareas-de-apoyo-a-inspecciones-en-los-operativos-de-c/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c473-intervenciones-y-tareas-de-apoyo-a-inspecciones-en-los-operativos-de-c/datapackage.yaml
  title: Contrato Frictionless Data Package de INTERVENCIONES Y TAREAS DE APOYO A INSPECCIONES EN LOS
    OPERATIVOS DE CONTROL A ESTABLECIMIENTOS DE EXPENDIO DE BEBIDAS ALCOHÓLICAS Y ALIMENTOS POR PARTE
    DE LA GUARDIA MUNICIPAL
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=473&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=473
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c473-intervenciones-y-tareas-de-apoyo-a-inspecciones-en-los-operativos-de-c/datapackage.yaml
    sha256: a86e58e67f15d965ccb135135e70d2396836da245af17dee44a5e93f76ae07c4
  distributions:
  - path: /nodes/c473-intervenciones-y-tareas-de-apoyo-a-inspecciones-en-los-operativos-de-c/data.csv
    sha256: db34c5d824f4c25d71df07ce1fb637e863e6b9d56d650b85fae55216380c1b80
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2015-01-01'
      end: '2025-12-31'
---

# INTERVENCIONES Y TAREAS DE APOYO A INSPECCIONES EN LOS OPERATIVOS DE CONTROL A ESTABLECIMIENTOS DE EXPENDIO DE BEBIDAS ALCOHÓLICAS Y ALIMENTOS POR PARTE DE LA GUARDIA MUNICIPAL

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INTERVENCIONES Y TAREAS DE APOYO A INSPECCIONES EN LOS OPERATIVOS DE CONTROL A ESTABLECIMIENTOS DE EXPENDIO DE BEBIDAS ALCOHÓLICAS Y ALIMENTOS DE PARTE DE LA GUARDIA MUNICIPAL, 2015 - 2021 (1) (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `473` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Seguridad Ciudadana - Unidad de la Guardia Municipal
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-11-10T20:27:31.333Z`
- **Registros extraídos:** 88 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c473-intervenciones-y-tareas-de-apoyo-a-inspecciones-en-los-operativos-de-c/datapackage.yaml) y [`data.csv`](../nodes/c473-intervenciones-y-tareas-de-apoyo-a-inspecciones-en-los-operativos-de-c/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: La Unidad de la Guardia Municipal realiza el apoyo correspondiente a las Unidades del Gobierno Autónomo Municipal de La Paz que tienen dentro de sus atribuciones realizar Operativos de control en los establecimientos de expendio y consumo de alimentos y bebidas alcohólicas
- Nota 2: Las intervenciones realizadas en los diferentes macrodistritos son a: restaurantes, bares y pensiones, discotecas, pubs y karaokes, salón de fiestas, peñas, whiskerias y clubes nocturnos, almacenes y tiendas de barrio, kioskos, snacks o vendedoras de bebidas alcohólicas en vía pública, campos deportivos y establecimientos

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c473-intervenciones-y-tareas-de-apoyo-a-inspecciones-en-los-operativos-de-c/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=473&o=c`, API `GET cuadro/473`).
