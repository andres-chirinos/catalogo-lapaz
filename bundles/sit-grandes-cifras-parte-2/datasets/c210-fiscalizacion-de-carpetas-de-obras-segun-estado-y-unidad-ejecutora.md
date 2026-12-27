---
type: Dataset
title: FISCALIZACIÓN DE CARPETAS DE OBRAS SEGÚN ESTADO Y UNIDAD EJECUTORA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: FISCALIZACIÓN DE CARPETAS DE OBRAS SEGÚN ESTADO Y
  UNIDAD EJECUTORA, 2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Infraestructura Pública.'
resource: /nodes/c210-fiscalizacion-de-carpetas-de-obras-segun-estado-y-unidad-ejecutora/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c210-fiscalizacion-de-carpetas-de-obras-segun-estado-y-unidad-ejecutora/datapackage.yaml
  title: Contrato Frictionless Data Package de FISCALIZACIÓN DE CARPETAS DE OBRAS SEGÚN ESTADO Y UNIDAD
    EJECUTORA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=210&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=210
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c210-fiscalizacion-de-carpetas-de-obras-segun-estado-y-unidad-ejecutora/datapackage.yaml
    sha256: 918deb89e22c15f63be8859e8460da2e37747b859d47292e78aa1cc5a7a15c50
  distributions:
  - path: /nodes/c210-fiscalizacion-de-carpetas-de-obras-segun-estado-y-unidad-ejecutora/data.csv
    sha256: ece5fbc62c4b09875e75c371c67742b31fb32f2ca171c04ee51a38cb8ada108d
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# FISCALIZACIÓN DE CARPETAS DE OBRAS SEGÚN ESTADO Y UNIDAD EJECUTORA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: FISCALIZACIÓN DE CARPETAS DE OBRAS SEGÚN ESTADO Y UNIDAD EJECUTORA, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `210` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Infraestructura Pública
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-14T20:46:22.875Z`
- **Registros extraídos:** 432 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c210-fiscalizacion-de-carpetas-de-obras-segun-estado-y-unidad-ejecutora/datapackage.yaml) y [`data.csv`](../nodes/c210-fiscalizacion-de-carpetas-de-obras-segun-estado-y-unidad-ejecutora/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Los datos incluyen solo Subalcaldías como unidades ejecutoras
- Nota 2: Para los datos del 2020, se ha evitado tener carpetas observadas y/o devueltas por la pandemia
- Nota 3: Para la gestión 2024 se estableció que las subalcaldías desarrollarían labores de fiscalización a través de su personal técnico, razón por la cual se decremento significativamente las labores de fiscalización a través de la Dirección de Fiscalización de Obras (DFO) de la Secretaría Municipal de Infraestructura Pública (SMIP)

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c210-fiscalizacion-de-carpetas-de-obras-segun-estado-y-unidad-ejecutora/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=210&o=c`, API `GET cuadro/210`).
