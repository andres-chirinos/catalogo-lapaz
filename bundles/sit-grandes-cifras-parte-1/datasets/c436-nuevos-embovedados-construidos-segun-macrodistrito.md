---
type: Dataset
title: NUEVOS EMBOVEDADOS CONSTRUIDOS SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NUEVOS EMBOVEDADOS CONSTRUIDOS SEGÚN MACRODISTRITO,
  2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Resiliencia y Gestión de Vulnerabilidades
  - Dirección de Reducción del Riesgo de Desastres.'
resource: /nodes/c436-nuevos-embovedados-construidos-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c436-nuevos-embovedados-construidos-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de NUEVOS EMBOVEDADOS CONSTRUIDOS SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=436&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=436
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c436-nuevos-embovedados-construidos-segun-macrodistrito/datapackage.yaml
    sha256: 5c02f71f88a62441ee196833ce8f9b281ba0ee5cf7addb596655ed18e1a8a67a
  distributions:
  - path: /nodes/c436-nuevos-embovedados-construidos-segun-macrodistrito/data.csv
    sha256: d14f20cac5f818af94aaa33219cdcc1f46037e3b1b32d7db592f89abc430bf84
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# NUEVOS EMBOVEDADOS CONSTRUIDOS SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NUEVOS EMBOVEDADOS CONSTRUIDOS SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `436` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Resiliencia y Gestión de Vulnerabilidades - Dirección de Reducción del Riesgo de Desastres
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-11T19:11:07.872Z`
- **Registros extraídos:** 96 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c436-nuevos-embovedados-construidos-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c436-nuevos-embovedados-construidos-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Desde la gestión 2021 no se consideran proyectos ejecutados por las subalcaldías
- Nota 2: En la gestión 2022 no se realizaron nuevos embovedados
- Nota 3: Desde la gestión 2023 se consideran los proyectos que cuentan con recepción definitiva, provisional e inicio de obra

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c436-nuevos-embovedados-construidos-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=436&o=c`, API `GET cuadro/436`).
