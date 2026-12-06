---
type: Dataset
title: EMBOVEDADOS REPARADOS SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: EMBOVEDADOS REPARADOS SEGÚN MACRODISTRITO, 2010 -
  2021 (p) ((En número)). Fuente: Secretaría Municipal de Resiliencia y Gestión de Vulnerabilidades -
  Dirección de Reducción del Riesgo de Desastres.'
resource: /nodes/c438-embovedados-reparados-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c438-embovedados-reparados-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de EMBOVEDADOS REPARADOS SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=438&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=438
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c438-embovedados-reparados-segun-macrodistrito/datapackage.yaml
    sha256: 1c825043716cacbe66b128398f57e283b4cdac7cfa712cfb93e8e0d505f86ab0
  distributions:
  - path: /nodes/c438-embovedados-reparados-segun-macrodistrito/data.csv
    sha256: e631826adb8de83ccdd03b4df2fd796fb1c8c61077ce21bb34fc4068c2706718
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# EMBOVEDADOS REPARADOS SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: EMBOVEDADOS REPARADOS SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `438` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Resiliencia y Gestión de Vulnerabilidades - Dirección de Reducción del Riesgo de Desastres
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-11T20:25:28.799Z`
- **Registros extraídos:** 112 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c438-embovedados-reparados-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c438-embovedados-reparados-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Desde la gestión 2021 no se consideran proyectos ejecutados por las subalcaldías
- Nota 2: Desde la gestión 2023 se consideran los proyectos que cuentan con recepción definitiva, provisional e inicio de obra

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c438-embovedados-reparados-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=438&o=c`, API `GET cuadro/438`).
