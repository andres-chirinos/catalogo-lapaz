---
type: Dataset
title: PRECIO PROMEDIO DE MATERIALES DE CONSTRUCCIÓN SEGÚN ARTÍCULO (BASE 2002)
description: 'MUNICIPIO DE LA PAZ: PRECIO PROMEDIO DE MATERIALES DE CONSTRUCCIÓN SEGÚN ARTÍCULO, 2010
  - 2021 (p) ((En bolivianos)). Fuente: Instituto Nacional de Estadística.'
resource: /nodes/c262-precio-promedio-de-materiales-de-construccion-segun-articulo-base-2002/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c262-precio-promedio-de-materiales-de-construccion-segun-articulo-base-2002/datapackage.yaml
  title: Contrato Frictionless Data Package de PRECIO PROMEDIO DE MATERIALES DE CONSTRUCCIÓN SEGÚN ARTÍCULO
    (BASE 2002)
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=262&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=262
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c262-precio-promedio-de-materiales-de-construccion-segun-articulo-base-2002/datapackage.yaml
    sha256: d8b211bedff91623db1aa9a64da223cd2452c4b878e0b1837cecbe574291e728
  distributions:
  - path: /nodes/c262-precio-promedio-de-materiales-de-construccion-segun-articulo-base-2002/data.csv
    sha256: 977e5497f49f0bcd5799770cc76cc953b85e1b95434132132ac5bbd567643519
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2021-12-31'
---

# PRECIO PROMEDIO DE MATERIALES DE CONSTRUCCIÓN SEGÚN ARTÍCULO (BASE 2002)

MUNICIPIO DE LA PAZ: PRECIO PROMEDIO DE MATERIALES DE CONSTRUCCIÓN SEGÚN ARTÍCULO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `262` (Capítulo 2: Información General)
- **Fuente institucional:** Instituto Nacional de Estadística
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2024-08-22T21:23:27.135Z`
- **Registros extraídos:** 768 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c262-precio-promedio-de-materiales-de-construccion-segun-articulo-base-2002/datapackage.yaml) y [`data.csv`](../nodes/c262-precio-promedio-de-materiales-de-construccion-segun-articulo-base-2002/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) La información comprende el primer trimestre del año 2021, dado que el Índice del Costo de la Construcción presenta cambio de estructura y periodicidad.

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c262-precio-promedio-de-materiales-de-construccion-segun-articulo-base-2002/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=262&o=c`, API `GET cuadro/262`).
