---
type: Dataset
title: PRINCIPALES INDICADORES DE ENDEUDAMIENTO
description: 'PRINCIPALES INDICADORES DE ENDEUDAMIENTO ((En porcentaje)). Fuente: Secretaría Ejecutiva
  Municipal de Gestión Eficiente - Dirección de Finanzas.'
resource: /nodes/c367-principales-indicadores-de-endeudamiento/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c367-principales-indicadores-de-endeudamiento/datapackage.yaml
  title: Contrato Frictionless Data Package de PRINCIPALES INDICADORES DE ENDEUDAMIENTO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=367&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=367
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c367-principales-indicadores-de-endeudamiento/datapackage.yaml
    sha256: 3a35238e74a04d5b9fdefdd30bf7a281674b29974c8e4616f1e761579ce4915b
  distributions:
  - path: /nodes/c367-principales-indicadores-de-endeudamiento/data.csv
    sha256: b6b775827b2c1c09b4c2cfc78f4bdbaa05106003936c93420f5f28040fe771d7
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PRINCIPALES INDICADORES DE ENDEUDAMIENTO

PRINCIPALES INDICADORES DE ENDEUDAMIENTO.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `367` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Ejecutiva Municipal de Gestión Eficiente - Dirección de Finanzas
- **Unidad de medida:** (En porcentaje)
- **Última actualización SIT:** `2026-09-15T18:36:55.602Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c367-principales-indicadores-de-endeudamiento/datapackage.yaml) y [`data.csv`](../nodes/c367-principales-indicadores-de-endeudamiento/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota1: A partir de la gestión 2013 se ajusta el cálculo de indicadores de acuerdo a lo establecido en la Resolución Ministerial Nº 276 de fecha 10 de mayo de 2013
- Nota 2: A partir de la gestión 2021 se ajusta el cálculo de indicadores de acuerdo a lo establecido en la Resolución Ministerial Nº 307 de fecha 9 de septiembre de 2021
- Nota 3: A partir de la gestión 2022 se ajusta el cálculo de indicadores de acuerdo a lo establecido en la Resolución Ministerial Nº338 de fecha 22 de septiembre de 2022
- Nota 4: De acuerdo a la normativa vigente el Servicio de la Deuda y el Valor Presente de la Deuda no podrán exceder el 20% y 200%; respectivamente, del promedio de los ingresos corrientes recurrentes de los últimos cuatro años

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c367-principales-indicadores-de-endeudamiento/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=367&o=c`, API `GET cuadro/367`).
