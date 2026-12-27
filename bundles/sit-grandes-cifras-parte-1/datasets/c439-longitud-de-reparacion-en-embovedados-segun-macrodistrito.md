---
type: Dataset
title: LONGITUD DE REPARACIÓN EN EMBOVEDADOS SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: LONGITUD DE REPARACIÓN EN EMBOVEDADOS SEGÚN MACRODISTRITO,
  2010 - 2021 (p) ((En metros lineales)). Fuente: Secretaría Municipal de Resiliencia y Gestión de Vulnerabilidades
  - Dirección de Reducción del Riesgo de Desastres.'
resource: /nodes/c439-longitud-de-reparacion-en-embovedados-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c439-longitud-de-reparacion-en-embovedados-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de LONGITUD DE REPARACIÓN EN EMBOVEDADOS SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=439&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=439
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c439-longitud-de-reparacion-en-embovedados-segun-macrodistrito/datapackage.yaml
    sha256: 794ecb37991d546fea2c688ff8effb2f80349c197aa0733064e2679125525ec5
  distributions:
  - path: /nodes/c439-longitud-de-reparacion-en-embovedados-segun-macrodistrito/data.csv
    sha256: aa5a25b0270ec4740058691e3e54527a8ae0d33156c043c5afac73bd195bda70
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# LONGITUD DE REPARACIÓN EN EMBOVEDADOS SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: LONGITUD DE REPARACIÓN EN EMBOVEDADOS SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `439` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Resiliencia y Gestión de Vulnerabilidades - Dirección de Reducción del Riesgo de Desastres
- **Unidad de medida:** (En metros lineales)
- **Última actualización SIT:** `2026-09-11T20:26:25.011Z`
- **Registros extraídos:** 112 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c439-longitud-de-reparacion-en-embovedados-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c439-longitud-de-reparacion-en-embovedados-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota1: Desde la gestión 2021 no se consideran proyectos ejecutados por las subalacaldías
- Nota2 : Desde la gestión 2023 se consideran los proyectos que cuentan con recepción definitiva, provisional e inicio de obra

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c439-longitud-de-reparacion-en-embovedados-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=439&o=c`, API `GET cuadro/439`).
