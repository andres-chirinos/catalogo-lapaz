---
type: Dataset
title: VÍAS EMPEDRADAS (1) SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: VÍAS EMPEDRADAS (1) SEGÚN MACRODISTRITO, 2010 - 2020
  (p) ((En número de vías)). Fuente: Subalcaldías.'
resource: /nodes/c568-vias-empedradas-1-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c568-vias-empedradas-1-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de VÍAS EMPEDRADAS (1) SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=568&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=568
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c568-vias-empedradas-1-segun-macrodistrito/datapackage.yaml
    sha256: 7dc312267bb7cf30a6469cdf654ef73786b980290fb83fd2876cdcab1b943eb4
  distributions:
  - path: /nodes/c568-vias-empedradas-1-segun-macrodistrito/data.csv
    sha256: 7a54f1f9f87f06a4d14e2115144cf0fc2c9be63edd3865da46bb918e8818b688
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# VÍAS EMPEDRADAS (1) SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: VÍAS EMPEDRADAS (1) SEGÚN MACRODISTRITO, 2010 - 2020 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `568` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Subalcaldías
- **Unidad de medida:** (En número de vías)
- **Última actualización SIT:** `2026-09-11T22:22:02.553Z`
- **Registros extraídos:** 144 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c568-vias-empedradas-1-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c568-vias-empedradas-1-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Los datos de empedrado no incluyen las intervenciones realizadas por el Programa Barrios de Verdad y de Mil Colores por tratarse de un registro que obedece a un criterio diferente de cuantificación

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c568-vias-empedradas-1-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=568&o=c`, API `GET cuadro/568`).
