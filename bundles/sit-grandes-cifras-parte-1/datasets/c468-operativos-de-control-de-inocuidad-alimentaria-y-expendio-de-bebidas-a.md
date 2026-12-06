---
type: Dataset
title: OPERATIVOS DE CONTROL DE INOCUIDAD ALIMENTARIA Y EXPENDIO DE BEBIDAS ALCOHÓLICAS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: OPERATIVOS DE CONTROL DE CALIDAD SANITARIA Y SALUBRIDAD,
  2010 - 2021 (p) ((En número)). Fuente: Despacho Alcalde Municipal - Intendencia Municipal.'
resource: /nodes/c468-operativos-de-control-de-inocuidad-alimentaria-y-expendio-de-bebidas-a/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c468-operativos-de-control-de-inocuidad-alimentaria-y-expendio-de-bebidas-a/datapackage.yaml
  title: Contrato Frictionless Data Package de OPERATIVOS DE CONTROL DE INOCUIDAD ALIMENTARIA Y EXPENDIO
    DE BEBIDAS ALCOHÓLICAS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=468&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=468
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c468-operativos-de-control-de-inocuidad-alimentaria-y-expendio-de-bebidas-a/datapackage.yaml
    sha256: 6c14eb45615ebe57f5502b2a1f181c9817caa32f5b5f977778aa693d3318640c
  distributions:
  - path: /nodes/c468-operativos-de-control-de-inocuidad-alimentaria-y-expendio-de-bebidas-a/data.csv
    sha256: fa974e5881adccbd64d8e4212837e88bd9b8918d68bc974efcf871c7ff9bc41a
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# OPERATIVOS DE CONTROL DE INOCUIDAD ALIMENTARIA Y EXPENDIO DE BEBIDAS ALCOHÓLICAS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: OPERATIVOS DE CONTROL DE CALIDAD SANITARIA Y SALUBRIDAD, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `468` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Despacho Alcalde Municipal - Intendencia Municipal
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-07T20:48:23.274Z`
- **Registros extraídos:** 96 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c468-operativos-de-control-de-inocuidad-alimentaria-y-expendio-de-bebidas-a/datapackage.yaml) y [`data.csv`](../nodes/c468-operativos-de-control-de-inocuidad-alimentaria-y-expendio-de-bebidas-a/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) A partir de la gestión 2012, se separó la Guardia Municipal de la Intendencia Municipal, por lo que las inspecciones, notificaciones y muestras remitidas a Laboratorio corresponden únicamente a la Intendencia Municipal. del mismo modo, a partir de la gestión 2012 las clausuras únicamente las realizan las Subalcaldías
- (2) Desde la gestión 2022 se incluyo información referente a los operativos , controles y las suspensiones
- (3) En la gestión 2024 la Intendencia Municipal pasa a depender de las Subalcaldías, convirtiéndose de esta manera en Intendencia Municipal Macrodistrital
- (4) A partir de la gestión 2025 por Decreto Municipal Nro. 14/2025 de fecha 18/06/2025, las siete unidades de Intendencias Macrodistritales pasan a depender de la Dirección Municipal de Gobernabilidad y a habilitarse una Intendencia Municipal

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c468-operativos-de-control-de-inocuidad-alimentaria-y-expendio-de-bebidas-a/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=468&o=c`, API `GET cuadro/468`).
