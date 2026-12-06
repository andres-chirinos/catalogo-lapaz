---
type: Dataset
title: EMPRESAS DE TRANSPORTE NACIONAL E INTERNACIONAL EN LA TERMINAL DE BUSES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: EMPRESAS DE TRANSPORTE NACIONAL E INTERNACIONAL EN
  LA TERMINAL DE BUSES, SEGÚN GESTIÓN, 2010 - 2021 (p) ((En número)). Fuente: Entidad Descentralizada
  Municipal Terminal de Buses La Paz.'
resource: /nodes/c538-empresas-de-transporte-nacional-e-internacional-en-la-terminal-de-buse/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c538-empresas-de-transporte-nacional-e-internacional-en-la-terminal-de-buse/datapackage.yaml
  title: Contrato Frictionless Data Package de EMPRESAS DE TRANSPORTE NACIONAL E INTERNACIONAL EN LA TERMINAL
    DE BUSES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=538&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=538
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c538-empresas-de-transporte-nacional-e-internacional-en-la-terminal-de-buse/datapackage.yaml
    sha256: 0529eb5cda7dcf4a3d5658b5baba1cb28f9356145e6599132f44dee371c172b1
  distributions:
  - path: /nodes/c538-empresas-de-transporte-nacional-e-internacional-en-la-terminal-de-buse/data.csv
    sha256: a205cc0cdfbc5a9b5f875cb2e62f853a1991b1648c530060458d0f0dc8454fd5
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# EMPRESAS DE TRANSPORTE NACIONAL E INTERNACIONAL EN LA TERMINAL DE BUSES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: EMPRESAS DE TRANSPORTE NACIONAL E INTERNACIONAL EN LA TERMINAL DE BUSES, SEGÚN GESTIÓN, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `538` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Entidad Descentralizada Municipal Terminal de Buses La Paz
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-11T15:33:51.704Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c538-empresas-de-transporte-nacional-e-internacional-en-la-terminal-de-buse/datapackage.yaml) y [`data.csv`](../nodes/c538-empresas-de-transporte-nacional-e-internacional-en-la-terminal-de-buse/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: En la gestión 2021 las empresas de transporte internacional no renovaron contratos debido al cierre de fronteras por la crisis sanitaria por COVID-19

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c538-empresas-de-transporte-nacional-e-internacional-en-la-terminal-de-buse/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=538&o=c`, API `GET cuadro/538`).
