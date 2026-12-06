---
type: Dataset
title: RECOLECCIÓN Y TRANSPORTE DE RESIDUOS PATÓGENOS, A LOS RELLENOS SANITARIOS "NUEVO JARDÍN DE ALPACOMA"
  Y "SAK´A CHURU", 2011-2024 (p)
description: En 2024, se recolectaron y transportaron 919 toneladas de residuos patógenos a los rellenos
  sanitarios "nuevo jardín de alpacoma" y "Sak`a Churu"
resource: /nodes/recoleccion-y-transporte-de-residuos-patogenos-a-los-rellenos-sanitarios-nuevo-jardin/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/recoleccion-y-transporte-de-residuos-patogenos-a-los-rellenos-sanitarios-nuevo-jardin/datapackage.yaml
  title: Contrato Frictionless Data Package de RECOLECCIÓN Y TRANSPORTE DE RESIDUOS PATÓGENOS, A LOS RELLENOS
    SANITARIOS "NUEVO JARDÍN DE ALPACOMA" Y "SAK´A CHURU", 2011-2024 (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=176)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F176.csv
  title: Espejo histórico en Kaggle (datasets/176.csv)
- id: directrices-gamlp
  resource: /rules/directrices-estadisticas-gamlp.md
  title: Directrices Estadísticas y Convenciones Metodológicas del GAMLP
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:15:43Z'
x-odkn:
  coverage:
    temporal:
      start: '2011-01-01'
      end: '2024-12-31'
      accrual_periodicity: P1Y
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/recoleccion-y-transporte-de-residuos-patogenos-a-los-rellenos-sanitarios-nuevo-jardin/datapackage.yaml
    sha256: 043fcf7fec1c81013be4c8ce99d81d4c2bd91c1c9145bf6a0621b23e615e9bc2
  distributions:
  - path: /nodes/recoleccion-y-transporte-de-residuos-patogenos-a-los-rellenos-sanitarios-nuevo-jardin/data.csv
    sha256: a61fcd85e8297fda800699e92d68fbe2ab82c9a771c51937b747488863927317
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/176
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# RECOLECCIÓN Y TRANSPORTE DE RESIDUOS PATÓGENOS, A LOS RELLENOS SANITARIOS "NUEVO JARDÍN DE ALPACOMA" Y "SAK´A CHURU", 2011-2024 (p)

En 2024, se recolectaron y transportaron 919 toneladas de residuos patógenos a los rellenos sanitarios "nuevo jardín de alpacoma" y "Sak`a Churu"[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Residuos Sólidos y Servicios Municipales
- **Entidad custodia / fuente:** Sistema de Regulación y Supervisión Municipal
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=176` (última actualización SIT: `2025-07-23T19:56:01.339Z`).[^sit-datos-abiertos]
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/recoleccion-y-transporte-de-residuos-patogenos-a-los-rellenos-sanitarios-nuevo-jardin/datapackage.yaml) y [`data.csv`](../nodes/recoleccion-y-transporte-de-residuos-patogenos-a-los-rellenos-sanitarios-nuevo-jardin/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/recoleccion-y-transporte-de-residuos-patogenos-a-los-rellenos-sanitarios-nuevo-jardin/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=176`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/176.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
