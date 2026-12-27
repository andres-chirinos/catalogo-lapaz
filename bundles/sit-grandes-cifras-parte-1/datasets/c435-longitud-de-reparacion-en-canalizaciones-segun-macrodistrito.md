---
type: Dataset
title: LONGITUD DE REPARACIÓN EN CANALIZACIONES SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: LONGITUD DE REPARACIÓN EN CANALIZACIONES SEGÚN MACRODISTRITO,
  2010 - 2021 (p) ((En metros lineales)). Fuente: Secretaría Municipal de Resiliencia y Gestión de Vulnerabilidades
  - Dirección de Reducción del Riesgo de Desastres.'
resource: /nodes/c435-longitud-de-reparacion-en-canalizaciones-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c435-longitud-de-reparacion-en-canalizaciones-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de LONGITUD DE REPARACIÓN EN CANALIZACIONES SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=435&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=435
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c435-longitud-de-reparacion-en-canalizaciones-segun-macrodistrito/datapackage.yaml
    sha256: 8c23b5399cb4475114bf992b5c6ccd9c8056b9873ab7ec87321740cbbdacfe66
  distributions:
  - path: /nodes/c435-longitud-de-reparacion-en-canalizaciones-segun-macrodistrito/data.csv
    sha256: ea53398f3972388f358b67562577cfe5500af393f22b95ea1a92d52d50e2e82c
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# LONGITUD DE REPARACIÓN EN CANALIZACIONES SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: LONGITUD DE REPARACIÓN EN CANALIZACIONES SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `435` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Resiliencia y Gestión de Vulnerabilidades - Dirección de Reducción del Riesgo de Desastres
- **Unidad de medida:** (En metros lineales)
- **Última actualización SIT:** `2026-09-11T21:25:58.405Z`
- **Registros extraídos:** 128 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c435-longitud-de-reparacion-en-canalizaciones-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c435-longitud-de-reparacion-en-canalizaciones-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota1: Desde la gestión 2021 no se consideran proyectos ejecutados por las subalacaldías
- Nota 2: Desde la gestión 2023 se consideran los proyectos que cuentan con recepción definitiva, provisional e inicio de obra

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c435-longitud-de-reparacion-en-canalizaciones-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=435&o=c`, API `GET cuadro/435`).
