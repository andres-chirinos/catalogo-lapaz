---
type: Dataset
title: PRESTACIONES DEL SEGURO BÁSICO DE SALUD, SEGURO UNIVERSAL MATERNO INFANTIL, PRESTACIONES DE SERVICIO
  DE SALUD INTEGRAL Y SISTEMA UNICO DE SALUD
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PRESTACIONES DEL SEGURO BÁSICO DE SALUD, SEGURO UNIVERSAL
  MATERNO INFANTIL, PRESTACIONES DE SERVICIO DE SALUD INTEGRAL Y SISTEMA UNICO DE SALUD 2010 - 2021 (p)
  ((En número)). Fuente: Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes.'
resource: /nodes/c163-prestaciones-del-seguro-basico-de-salud-seguro-universal-materno-infan/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c163-prestaciones-del-seguro-basico-de-salud-seguro-universal-materno-infan/datapackage.yaml
  title: Contrato Frictionless Data Package de PRESTACIONES DEL SEGURO BÁSICO DE SALUD, SEGURO UNIVERSAL
    MATERNO INFANTIL, PRESTACIONES DE SERVICIO DE SALUD INTEGRAL Y SISTEMA UNICO DE SALUD
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=163&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=163
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c163-prestaciones-del-seguro-basico-de-salud-seguro-universal-materno-infan/datapackage.yaml
    sha256: b8c3d88c082614982c22a09a13eafb898de4a6032cf303a8710771d88d0734a2
  distributions:
  - path: /nodes/c163-prestaciones-del-seguro-basico-de-salud-seguro-universal-materno-infan/data.csv
    sha256: 18088c10e40619e72a5b0d33e3605cf854ce395435615e6478bebc0168bff9e2
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PRESTACIONES DEL SEGURO BÁSICO DE SALUD, SEGURO UNIVERSAL MATERNO INFANTIL, PRESTACIONES DE SERVICIO DE SALUD INTEGRAL Y SISTEMA UNICO DE SALUD

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PRESTACIONES DEL SEGURO BÁSICO DE SALUD, SEGURO UNIVERSAL MATERNO INFANTIL, PRESTACIONES DE SERVICIO DE SALUD INTEGRAL Y SISTEMA UNICO DE SALUD 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `163` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-05-21T17:01:25.981Z`
- **Registros extraídos:** 80 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c163-prestaciones-del-seguro-basico-de-salud-seguro-universal-materno-infan/datapackage.yaml) y [`data.csv`](../nodes/c163-prestaciones-del-seguro-basico-de-salud-seguro-universal-materno-infan/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- SBS: Seguro Básico de Salud
- SUMI: Seguro Universal Materno Infantil
- PSSI: Prestaciones de Servicios de Salud Integral
- SUS: Sistema Unico de Salud

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c163-prestaciones-del-seguro-basico-de-salud-seguro-universal-materno-infan/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=163&o=c`, API `GET cuadro/163`).
