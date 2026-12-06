---
type: Dataset
title: GASTO TURÍSTICO DE EXTRANJEROS EN EL PAÍS SEGÚN TIPO DE GASTO
description: 'BOLIVIA: GASTO TURÍSTICO DE EXTRANJEROS EN EL PAÍS SEGÚN TIPO DE GASTO 2010 - 2021 (p) ((En
  millones de dólares estadounidenses)). Fuente: Instituto Nacional de Estadística - Viceministerio de
  Turismo - Políticas y Estrategias Turísticas.'
resource: /nodes/c336-gasto-turistico-de-extranjeros-en-el-pais-segun-tipo-de-gasto/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c336-gasto-turistico-de-extranjeros-en-el-pais-segun-tipo-de-gasto/datapackage.yaml
  title: Contrato Frictionless Data Package de GASTO TURÍSTICO DE EXTRANJEROS EN EL PAÍS SEGÚN TIPO DE
    GASTO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=336&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=336
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c336-gasto-turistico-de-extranjeros-en-el-pais-segun-tipo-de-gasto/datapackage.yaml
    sha256: 45127c6d61119ade28dd6bc276453a6cab663568f18daebf3a08f550a734872c
  distributions:
  - path: /nodes/c336-gasto-turistico-de-extranjeros-en-el-pais-segun-tipo-de-gasto/data.csv
    sha256: 2f59ed15455de9e389ee359e660ef3626f00479f3511a812f9aec5dbad3223a2
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# GASTO TURÍSTICO DE EXTRANJEROS EN EL PAÍS SEGÚN TIPO DE GASTO

BOLIVIA: GASTO TURÍSTICO DE EXTRANJEROS EN EL PAÍS SEGÚN TIPO DE GASTO 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `336` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Instituto Nacional de Estadística - Viceministerio de Turismo - Políticas y Estrategias Turísticas
- **Unidad de medida:** (En millones de dólares estadounidenses)
- **Última actualización SIT:** `2026-11-17T14:58:48.727Z`
- **Registros extraídos:** 48 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c336-gasto-turistico-de-extranjeros-en-el-pais-segun-tipo-de-gasto/datapackage.yaml) y [`data.csv`](../nodes/c336-gasto-turistico-de-extranjeros-en-el-pais-segun-tipo-de-gasto/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Comprende la compra de suvenires, artesanías, vestimenta, regalos, etc.
- (2) Comprende los gastos en Transporte, Alimentación y Esparcimiento

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c336-gasto-turistico-de-extranjeros-en-el-pais-segun-tipo-de-gasto/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=336&o=c`, API `GET cuadro/336`).
