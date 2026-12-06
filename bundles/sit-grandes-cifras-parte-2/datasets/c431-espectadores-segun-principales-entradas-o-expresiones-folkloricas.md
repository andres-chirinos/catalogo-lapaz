---
type: Dataset
title: ESPECTADORES SEGÚN PRINCIPALES ENTRADAS O EXPRESIONES FOLKLÓRICAS
description: 'MUNICIPIO DE LA PAZ: ESPECTADORES SEGÚN PRINCIPALES ENTRADAS O EXPRESIONES FOLKLÓRICAS,
  2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Culturas - Dirección de Promoción de
  la Diversidad Cultural y Patrimonio Inmaterial.'
resource: /nodes/c431-espectadores-segun-principales-entradas-o-expresiones-folkloricas/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c431-espectadores-segun-principales-entradas-o-expresiones-folkloricas/datapackage.yaml
  title: Contrato Frictionless Data Package de ESPECTADORES SEGÚN PRINCIPALES ENTRADAS O EXPRESIONES FOLKLÓRICAS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=431&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=431
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c431-espectadores-segun-principales-entradas-o-expresiones-folkloricas/datapackage.yaml
    sha256: 3c678b49bd6f99d62e420c24df2ad26815e8082f8f977d982f5ee649a6c89de3
  distributions:
  - path: /nodes/c431-espectadores-segun-principales-entradas-o-expresiones-folkloricas/data.csv
    sha256: 322502268809610085d6ae8dc006b6545c82cb5cbb527d30e56a4cb3ae028ceb
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# ESPECTADORES SEGÚN PRINCIPALES ENTRADAS O EXPRESIONES FOLKLÓRICAS

MUNICIPIO DE LA PAZ: ESPECTADORES SEGÚN PRINCIPALES ENTRADAS O EXPRESIONES FOLKLÓRICAS, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `431` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Culturas - Dirección de Promoción de la Diversidad Cultural y Patrimonio Inmaterial
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-10-06T19:19:36.857Z`
- **Registros extraídos:** 112 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c431-espectadores-segun-principales-entradas-o-expresiones-folkloricas/datapackage.yaml) y [`data.csv`](../nodes/c431-espectadores-segun-principales-entradas-o-expresiones-folkloricas/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: El número de espectadores se contabiliza en relación a las personas que compran su asiento y los espectadores apostados a lo largo de las entradas
- (1) La gestión 2020 sólo se realizador las entradas de Carnaval Paceño, después el municipio entró en cuarentena rígida y restricciones sanitarias por la pandemia de COVID-19
- (2) En la gestión 2021 no se realizaron entradas o expresiones folklóricas por las restricciones sanitarias por la pandemia de COVID-19
- (3) A partir de la gestión 2023, la SMP coadyuva con la recolección de datos de la cantidad de espectadores

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c431-espectadores-segun-principales-entradas-o-expresiones-folkloricas/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=431&o=c`, API `GET cuadro/431`).
