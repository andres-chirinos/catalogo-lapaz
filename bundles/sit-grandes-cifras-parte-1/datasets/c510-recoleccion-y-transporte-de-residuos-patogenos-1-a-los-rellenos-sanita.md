---
type: Dataset
title: RECOLECCIÓN Y TRANSPORTE DE RESIDUOS PATÓGENOS (1), A LOS RELLENOS SANITARIOS "NUEVO JARDÍN DE
  ALPACOMA" Y "SAK´A CHURU"
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RECOLECCIÓN Y TRANSPORTE DE RESIDUOS PATÓGENOS (1),
  A LOS RELLENOS SANITARIOS "NUEVO JARDÍN DE ALPACOMA" Y "SAK´A CHURU", 2011 - 2021 (p) ((En toneladas)).
  Fuente: Sistema de Regulación y Supervisión Municipal.'
resource: /nodes/c510-recoleccion-y-transporte-de-residuos-patogenos-1-a-los-rellenos-sanita/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c510-recoleccion-y-transporte-de-residuos-patogenos-1-a-los-rellenos-sanita/datapackage.yaml
  title: Contrato Frictionless Data Package de RECOLECCIÓN Y TRANSPORTE DE RESIDUOS PATÓGENOS (1), A LOS
    RELLENOS SANITARIOS "NUEVO JARDÍN DE ALPACOMA" Y "SAK´A CHURU"
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=510&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=510
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c510-recoleccion-y-transporte-de-residuos-patogenos-1-a-los-rellenos-sanita/datapackage.yaml
    sha256: f57446f1e2cc8b2f2659cf7c79ffa4c7509e64f94d415810c9f055d8d5a825c4
  distributions:
  - path: /nodes/c510-recoleccion-y-transporte-de-residuos-patogenos-1-a-los-rellenos-sanita/data.csv
    sha256: 020189df1233b68d2a4a28054c3941d5447689125d9be3d84e5423c8ff4ea653
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2011-01-01'
      end: '2025-12-31'
---

# RECOLECCIÓN Y TRANSPORTE DE RESIDUOS PATÓGENOS (1), A LOS RELLENOS SANITARIOS "NUEVO JARDÍN DE ALPACOMA" Y "SAK´A CHURU"

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RECOLECCIÓN Y TRANSPORTE DE RESIDUOS PATÓGENOS (1), A LOS RELLENOS SANITARIOS "NUEVO JARDÍN DE ALPACOMA" Y "SAK´A CHURU", 2011 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `510` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Sistema de Regulación y Supervisión Municipal
- **Unidad de medida:** (En toneladas)
- **Última actualización SIT:** `2026-10-14T21:43:38.906Z`
- **Registros extraídos:** 180 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c510-recoleccion-y-transporte-de-residuos-patogenos-1-a-los-rellenos-sanita/datapackage.yaml) y [`data.csv`](../nodes/c510-recoleccion-y-transporte-de-residuos-patogenos-1-a-los-rellenos-sanita/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: A partir de la gestión 2021 los residuos patógenos fueron ingresados al relleno Sanitario Sak´a Churu
- (1) Patógenos: Residuos Infecto Contagiosos

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c510-recoleccion-y-transporte-de-residuos-patogenos-1-a-los-rellenos-sanita/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=510&o=c`, API `GET cuadro/510`).
