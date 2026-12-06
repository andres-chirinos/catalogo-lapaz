---
type: Dataset
title: LONGITUD DE NUEVOS EMBOVEDADOS CONSTRUIDOS SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: LONGITUD DE NUEVOS EMBOVEDADOS CONSTRUIDOS SEGÚN
  MACRODISTRITO, 2010 - 2021 (p) ((En metros lineales)). Fuente: Secretaría Municipal de Resiliencia y
  Gestión de Vulnerabilidades - Dirección de Reducción del Riesgo de Desastres.'
resource: /nodes/c437-longitud-de-nuevos-embovedados-construidos-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c437-longitud-de-nuevos-embovedados-construidos-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de LONGITUD DE NUEVOS EMBOVEDADOS CONSTRUIDOS SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=437&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=437
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c437-longitud-de-nuevos-embovedados-construidos-segun-macrodistrito/datapackage.yaml
    sha256: 5643fc6ed5b91e89cf3fddfcd2c1a2c72ac34f3943c4253ff343d7dce307ae9a
  distributions:
  - path: /nodes/c437-longitud-de-nuevos-embovedados-construidos-segun-macrodistrito/data.csv
    sha256: 213facdc7c65a14081027508001b28cc4be0f59fc01118f5c632f98a5dd58fcb
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# LONGITUD DE NUEVOS EMBOVEDADOS CONSTRUIDOS SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: LONGITUD DE NUEVOS EMBOVEDADOS CONSTRUIDOS SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `437` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Resiliencia y Gestión de Vulnerabilidades - Dirección de Reducción del Riesgo de Desastres
- **Unidad de medida:** (En metros lineales)
- **Última actualización SIT:** `2026-09-11T19:18:27.654Z`
- **Registros extraídos:** 96 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c437-longitud-de-nuevos-embovedados-construidos-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c437-longitud-de-nuevos-embovedados-construidos-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Desde la gestión 2021 no se consideran proyectos ejecutados por las subalcaldias
- Nota 2: En la gestión 2022 no se realizaron nuevos embovedados
- Nota 3: Desde la gestión 2023 se consideran los proyectos que cuentan con recepción definitiva, provisional e inicio de obra

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c437-longitud-de-nuevos-embovedados-construidos-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=437&o=c`, API `GET cuadro/437`).
