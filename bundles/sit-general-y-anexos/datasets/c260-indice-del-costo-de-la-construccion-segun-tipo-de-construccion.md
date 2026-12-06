---
type: Dataset
title: ÍNDICE DEL COSTO DE LA CONSTRUCCIÓN SEGÚN TIPO DE CONSTRUCCIÓN
description: 'MUNICIPIO DE LA PAZ: ÍNDICE DEL COSTO DE LA CONSTRUCCIÓN SEGÚN TIPO DE CONSTRUCCIÓN, 2010
  - 2021 (p) ((Base 2002)). Fuente: Instituto Nacional de Estadística.'
resource: /nodes/c260-indice-del-costo-de-la-construccion-segun-tipo-de-construccion/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c260-indice-del-costo-de-la-construccion-segun-tipo-de-construccion/datapackage.yaml
  title: Contrato Frictionless Data Package de ÍNDICE DEL COSTO DE LA CONSTRUCCIÓN SEGÚN TIPO DE CONSTRUCCIÓN
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=260&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=260
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c260-indice-del-costo-de-la-construccion-segun-tipo-de-construccion/datapackage.yaml
    sha256: d3de885177500e9f404aabd5b24880a3b748379e431a39428e7c89b297d4e599
  distributions:
  - path: /nodes/c260-indice-del-costo-de-la-construccion-segun-tipo-de-construccion/data.csv
    sha256: d957d7e418c42fe42df3984addc999e1d0a40d52390572bbb09835415fbe148a
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2021-12-31'
---

# ÍNDICE DEL COSTO DE LA CONSTRUCCIÓN SEGÚN TIPO DE CONSTRUCCIÓN

MUNICIPIO DE LA PAZ: ÍNDICE DEL COSTO DE LA CONSTRUCCIÓN SEGÚN TIPO DE CONSTRUCCIÓN, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `260` (Capítulo 2: Información General)
- **Fuente institucional:** Instituto Nacional de Estadística
- **Unidad de medida:** (Base 2002)
- **Última actualización SIT:** `2024-09-16T18:42:55.413Z`
- **Registros extraídos:** 48 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c260-indice-del-costo-de-la-construccion-segun-tipo-de-construccion/datapackage.yaml) y [`data.csv`](../nodes/c260-indice-del-costo-de-la-construccion-segun-tipo-de-construccion/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Un número índice es una medida estadística que estudia las fluctuaciones o variaciones de una magnitud en relación al tiempo (serie de tiempo)
- Nota 2: Información no actualizada por el Instituto Nacional de Estadística
- (1) Datos actualizados hasta marzo de 2021

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c260-indice-del-costo-de-la-construccion-segun-tipo-de-construccion/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=260&o=c`, API `GET cuadro/260`).
