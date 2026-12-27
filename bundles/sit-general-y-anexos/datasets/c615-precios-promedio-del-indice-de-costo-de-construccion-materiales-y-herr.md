---
type: Dataset
title: PRECIOS PROMEDIO DEL INDICE DE COSTO DE CONSTRUCCIÓN, MATERIALES Y HERRAMIENTAS (BASE DIC-2020)
description: 'PRECIOS PROMEDIO DEL INDICE DE COSTO DE CONSTRUCCIÓN (BASE DIC-2020), MATERIALES Y HERRAMIENTAS
  ((En bolivianos)). Fuente: Instituto Nacional de Estadística.'
resource: /nodes/c615-precios-promedio-del-indice-de-costo-de-construccion-materiales-y-herr/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c615-precios-promedio-del-indice-de-costo-de-construccion-materiales-y-herr/datapackage.yaml
  title: Contrato Frictionless Data Package de PRECIOS PROMEDIO DEL INDICE DE COSTO DE CONSTRUCCIÓN, MATERIALES
    Y HERRAMIENTAS (BASE DIC-2020)
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=615&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=615
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c615-precios-promedio-del-indice-de-costo-de-construccion-materiales-y-herr/datapackage.yaml
    sha256: 277f6ff7286a7769a1331867849522982cbd0585e2d455bb988b7d454f7e611f
  distributions:
  - path: /nodes/c615-precios-promedio-del-indice-de-costo-de-construccion-materiales-y-herr/data.csv
    sha256: 524b405500732b944f75d783cc4bd94820ad75c1857363d0c9112b072921195c
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2021-01-01'
      end: '2025-12-31'
---

# PRECIOS PROMEDIO DEL INDICE DE COSTO DE CONSTRUCCIÓN, MATERIALES Y HERRAMIENTAS (BASE DIC-2020)

PRECIOS PROMEDIO DEL INDICE DE COSTO DE CONSTRUCCIÓN (BASE DIC-2020), MATERIALES Y HERRAMIENTAS.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `615` (Capítulo 2: Información General)
- **Fuente institucional:** Instituto Nacional de Estadística
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-11-16T21:36:32.070Z`
- **Registros extraídos:** 620 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c615-precios-promedio-del-indice-de-costo-de-construccion-materiales-y-herr/datapackage.yaml) y [`data.csv`](../nodes/c615-precios-promedio-del-indice-de-costo-de-construccion-materiales-y-herr/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: A partir de la gestión 2021 el Índice del Costo de la Construcción presenta un cambio de estructura y periodicidad, teniendo como base de cálculo diciembre - 2020.

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c615-precios-promedio-del-indice-de-costo-de-construccion-materiales-y-herr/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=615&o=c`, API `GET cuadro/615`).
