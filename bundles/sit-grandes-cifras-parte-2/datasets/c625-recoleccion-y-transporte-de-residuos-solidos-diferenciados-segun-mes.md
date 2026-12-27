---
type: Dataset
title: RECOLECCIÓN Y TRANSPORTE DE RESIDUOS SOLIDOS DIFERENCIADOS, SEGÚN MES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RECOLECCIÓN Y TRANSPORTE DE RESIDUOS SOLIDOS DIFERENCIADOS,
  SEGÚN MES, 2021 - 2023 (p) ((En toneladas)). Fuente: Sistema de Regulación y Supervisión Municipal.'
resource: /nodes/c625-recoleccion-y-transporte-de-residuos-solidos-diferenciados-segun-mes/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c625-recoleccion-y-transporte-de-residuos-solidos-diferenciados-segun-mes/datapackage.yaml
  title: Contrato Frictionless Data Package de RECOLECCIÓN Y TRANSPORTE DE RESIDUOS SOLIDOS DIFERENCIADOS,
    SEGÚN MES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=625&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=625
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c625-recoleccion-y-transporte-de-residuos-solidos-diferenciados-segun-mes/datapackage.yaml
    sha256: b1027040ea080f4e1040f29377fde2e63d06af7aec30c832fba878e750498cbc
  distributions:
  - path: /nodes/c625-recoleccion-y-transporte-de-residuos-solidos-diferenciados-segun-mes/data.csv
    sha256: 40efe84be8cb936621222523f27df97798719573d872fee53803ee9cffe80092
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2021-01-01'
      end: '2025-12-31'
---

# RECOLECCIÓN Y TRANSPORTE DE RESIDUOS SOLIDOS DIFERENCIADOS, SEGÚN MES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RECOLECCIÓN Y TRANSPORTE DE RESIDUOS SOLIDOS DIFERENCIADOS, SEGÚN MES, 2021 - 2023 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `625` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Sistema de Regulación y Supervisión Municipal
- **Unidad de medida:** (En toneladas)
- **Última actualización SIT:** `2026-10-14T21:34:21.526Z`
- **Registros extraídos:** 420 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c625-recoleccion-y-transporte-de-residuos-solidos-diferenciados-segun-mes/datapackage.yaml) y [`data.csv`](../nodes/c625-recoleccion-y-transporte-de-residuos-solidos-diferenciados-segun-mes/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Los datos reflejados en la tabla son valores de pesos de residuos solidos diferenciados, que son recolectados de los contenedores difereniados instalados en todo el municipio y trasportados por el servicio de ase urbano de municipio de La Paz
- (1) A partir del mes de noviembre 2021, el SIREMU controla y gestiona el registro de pesos de los residuos diferenciados ingresados al relleno sanitario mediante el Sistema de Control de Pesos SICOPE
- (2) Los residuos diferenciados inorgánicos refieren a residuos del servicio carga trasera que recolecta de manera conjunta (papel, cartón, plástico, vidrio) en el municipio de La Paz, el servicio inicia en agosto del 2022. Así también, los valores representan a los residuos diferenciados de empresas particulares que entregan este material en estas mismas condiciones
- (3) Corresponde a los Residuos orgánicos, que son llevados al Ex - Relleno Sanitario de Mallasa, por ser material para la elaboración de composta. El servicio de separación de este residuo inicia en marzo del 2023

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c625-recoleccion-y-transporte-de-residuos-solidos-diferenciados-segun-mes/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=625&o=c`, API `GET cuadro/625`).
