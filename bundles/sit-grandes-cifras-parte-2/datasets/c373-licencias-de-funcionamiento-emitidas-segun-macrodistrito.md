---
type: Dataset
title: LICENCIAS DE FUNCIONAMIENTO EMITIDAS SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: LICENCIAS DE FUNCIONAMIENTO EMITIDAS SEGÚN MACRODISTRITOS,
  2010 - 2021 (p) ((En número de licencias)). Fuente: Secretaría Ejecutiva Municipal - Dirección de Actividades
  Económicas, Promoción de Inversión y Turismo.'
resource: /nodes/c373-licencias-de-funcionamiento-emitidas-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c373-licencias-de-funcionamiento-emitidas-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de LICENCIAS DE FUNCIONAMIENTO EMITIDAS SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=373&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=373
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c373-licencias-de-funcionamiento-emitidas-segun-macrodistrito/datapackage.yaml
    sha256: a0098ea9941b03f196ac3ea35cf2e018186706a77285dcd06172ca96aeef7e29
  distributions:
  - path: /nodes/c373-licencias-de-funcionamiento-emitidas-segun-macrodistrito/data.csv
    sha256: 16a06160385ea92300cb325ca47dc824317c8030db2ab7b106212e9e3db329c2
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# LICENCIAS DE FUNCIONAMIENTO EMITIDAS SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: LICENCIAS DE FUNCIONAMIENTO EMITIDAS SEGÚN MACRODISTRITOS, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `373` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Ejecutiva Municipal - Dirección de Actividades Económicas, Promoción de Inversión y Turismo
- **Unidad de medida:** (En número de licencias)
- **Última actualización SIT:** `2026-09-10T20:04:56.000Z`
- **Registros extraídos:** 176 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c373-licencias-de-funcionamiento-emitidas-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c373-licencias-de-funcionamiento-emitidas-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Entre el año 2010 y 2012, las Subalcadías emitían licencias de funcionamiento solo para las actividades de "Alimentos y Bebidas"
- Nota 2: A partir del año 2010, la información corresponde al Sistema GENESIS II
- Nota 3: Hasta el año 2012, las licencias de funcionamiento para las Actividades Económicas diferentes a "Alimentos y Bebidas" eran emitidas por la Autoridad Tributaria Municipal
- Nota 4: Las Licencias para las Empresas de Radio Taxi son emitidas por la Dirección Especial de Movilidad, Transporte y Vialidad
- Nota 5: En la gestión 2022 en los Macrodistritos Hampaturi y Zongo no se registran licencias emitidas
- Nota 6: En la gestión 2025 en el Macrodistrito Hampaturi no se registran licencias emitidas
- ATM: Autoridad Tributaria Municipal
- s.d.: Sin Dato

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c373-licencias-de-funcionamiento-emitidas-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=373&o=c`, API `GET cuadro/373`).
