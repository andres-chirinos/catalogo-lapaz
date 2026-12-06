---
type: Dataset
title: POBLACIÓN EN CONDICIÓN DE POBREZA POR GASTO SEGÚN MACRODISTRITO Y DISTRITO
description: 'MUNICIPIO DE LA PAZ: POBLACIÓN EN CONDICIÓN DE POBREZA POR GASTO SEGÚN MACRODISTRITO Y DISTRITO,
  2012 ((En porcentaje)). Fuente: Secretaría Municipal de Planificación - Dirección de Investigación,
  Información y Estadísticas Municipales - Programa de Análisis e Investigación Municipal - Medición de
  la Pobreza en el Municipio de La Paz, 2012.'
resource: /nodes/c229-poblacion-en-condicion-de-pobreza-por-gasto-segun-macrodistrito-y-dist/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c229-poblacion-en-condicion-de-pobreza-por-gasto-segun-macrodistrito-y-dist/datapackage.yaml
  title: Contrato Frictionless Data Package de POBLACIÓN EN CONDICIÓN DE POBREZA POR GASTO SEGÚN MACRODISTRITO
    Y DISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=229&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=229
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c229-poblacion-en-condicion-de-pobreza-por-gasto-segun-macrodistrito-y-dist/datapackage.yaml
    sha256: 6254e3a5584d513d0125b5aaf15a94394fd240b7ee155697f5ff886e4e0ed577
  distributions:
  - path: /nodes/c229-poblacion-en-condicion-de-pobreza-por-gasto-segun-macrodistrito-y-dist/data.csv
    sha256: d15ae881761673975236e4636a4e41b7274b270e575f7e88b6935c270a48165d
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2012-01-01'
      end: '2023-12-31'
---

# POBLACIÓN EN CONDICIÓN DE POBREZA POR GASTO SEGÚN MACRODISTRITO Y DISTRITO

MUNICIPIO DE LA PAZ: POBLACIÓN EN CONDICIÓN DE POBREZA POR GASTO SEGÚN MACRODISTRITO Y DISTRITO, 2012.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `229` (Capítulo 2: Información General)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Programa de Análisis e Investigación Municipal - Medición de la Pobreza en el Municipio de La Paz, 2012
- **Unidad de medida:** (En porcentaje)
- **Última actualización SIT:** `2026-11-12T20:03:33.865Z`
- **Registros extraídos:** 132 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c229-poblacion-en-condicion-de-pobreza-por-gasto-segun-macrodistrito-y-dist/datapackage.yaml) y [`data.csv`](../nodes/c229-poblacion-en-condicion-de-pobreza-por-gasto-segun-macrodistrito-y-dist/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c229-poblacion-en-condicion-de-pobreza-por-gasto-segun-macrodistrito-y-dist/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=229&o=c`, API `GET cuadro/229`).
