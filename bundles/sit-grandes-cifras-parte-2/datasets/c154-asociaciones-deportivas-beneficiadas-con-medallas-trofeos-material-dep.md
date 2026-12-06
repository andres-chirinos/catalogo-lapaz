---
type: Dataset
title: ASOCIACIONES DEPORTIVAS BENEFICIADAS CON MEDALLAS, TROFEOS, MATERIAL DEPORTIVO Y PRENDAS DEPORTIVAS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ASOCIACIONES DEPORTIVAS BENEFICIADAS CON MEDALLAS,
  TROFEOS, MATERIAL DEPORTIVO Y PRENDAS DEPORTIVAS, 2010 - 2021 (p) ((En número)). Fuente: Secretaría
  Municipal de Desarrollo Humano - Dirección de Salud y Deportes.'
resource: /nodes/c154-asociaciones-deportivas-beneficiadas-con-medallas-trofeos-material-dep/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c154-asociaciones-deportivas-beneficiadas-con-medallas-trofeos-material-dep/datapackage.yaml
  title: Contrato Frictionless Data Package de ASOCIACIONES DEPORTIVAS BENEFICIADAS CON MEDALLAS, TROFEOS,
    MATERIAL DEPORTIVO Y PRENDAS DEPORTIVAS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=154&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=154
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c154-asociaciones-deportivas-beneficiadas-con-medallas-trofeos-material-dep/datapackage.yaml
    sha256: 4bd8cf0fc81c218677c78bc40f5cb5f67e5f282f0a062e0253178ea0fe615b79
  distributions:
  - path: /nodes/c154-asociaciones-deportivas-beneficiadas-con-medallas-trofeos-material-dep/data.csv
    sha256: 126aeff3ca8090604869888d93808025a7c6e138185a9f212ed45d29c2f47db3
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# ASOCIACIONES DEPORTIVAS BENEFICIADAS CON MEDALLAS, TROFEOS, MATERIAL DEPORTIVO Y PRENDAS DEPORTIVAS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ASOCIACIONES DEPORTIVAS BENEFICIADAS CON MEDALLAS, TROFEOS, MATERIAL DEPORTIVO Y PRENDAS DEPORTIVAS, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `154` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-05-21T16:46:35.786Z`
- **Registros extraídos:** 2592 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c154-asociaciones-deportivas-beneficiadas-con-medallas-trofeos-material-dep/datapackage.yaml) y [`data.csv`](../nodes/c154-asociaciones-deportivas-beneficiadas-con-medallas-trofeos-material-dep/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: A partir de la gestión 2010 las disciplinas de Fisicoculturismo, Fitness y Levantamiento de Potencia fueron fusionadas a través de la Asociación de Fisicoculturismo, Levantamiento de Potencia, Fitness y Aeróbicos
- Nota 2: En la gestión 2022 se observa bajos niveles debido al cambio de presupuesto
- AMDEF: Asociación municipal de deporte estudiantil

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c154-asociaciones-deportivas-beneficiadas-con-medallas-trofeos-material-dep/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=154&o=c`, API `GET cuadro/154`).
