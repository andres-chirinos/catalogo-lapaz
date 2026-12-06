---
type: Dataset
title: RECAUDACIÓN POR AUTORIZACIONES DE CASETAS, DEPÓSITOS, KIOSCOS Y ESPACIOS EN LA TERMINAL DE BUSES
  MINASA SEGÚN MES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RECAUDACIÓN POR AUTORIZACIONES DE CASETAS, DEPÓSITOS,
  KIOSCOS Y ESPACIOS EN LA TERMINAL DE BUSES MINASA SEGÚN MES, 2017 - 2021 (p) ((En bolivianos)). Fuente:
  Entidad Descentralizada Municipal Terminal de Buses La Paz - Terminal Minasa.'
resource: /nodes/c551-recaudacion-por-autorizaciones-de-casetas-depositos-kioscos-y-espacios/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c551-recaudacion-por-autorizaciones-de-casetas-depositos-kioscos-y-espacios/datapackage.yaml
  title: Contrato Frictionless Data Package de RECAUDACIÓN POR AUTORIZACIONES DE CASETAS, DEPÓSITOS, KIOSCOS
    Y ESPACIOS EN LA TERMINAL DE BUSES MINASA SEGÚN MES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=551&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=551
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c551-recaudacion-por-autorizaciones-de-casetas-depositos-kioscos-y-espacios/datapackage.yaml
    sha256: a07dda5a77266671e55b95adb20b589a8a3fc8a8f973dfb6cf9371dba1c777b6
  distributions:
  - path: /nodes/c551-recaudacion-por-autorizaciones-de-casetas-depositos-kioscos-y-espacios/data.csv
    sha256: 2687ad6539a88810baf5cb39de7b0fb308359c592dc8706fcd1eb6659db947e5
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2017-01-01'
      end: '2025-12-31'
---

# RECAUDACIÓN POR AUTORIZACIONES DE CASETAS, DEPÓSITOS, KIOSCOS Y ESPACIOS EN LA TERMINAL DE BUSES MINASA SEGÚN MES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RECAUDACIÓN POR AUTORIZACIONES DE CASETAS, DEPÓSITOS, KIOSCOS Y ESPACIOS EN LA TERMINAL DE BUSES MINASA SEGÚN MES, 2017 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `551` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Entidad Descentralizada Municipal Terminal de Buses La Paz - Terminal Minasa
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-09-10T17:59:36.969Z`
- **Registros extraídos:** 108 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c551-recaudacion-por-autorizaciones-de-casetas-depositos-kioscos-y-espacios/datapackage.yaml) y [`data.csv`](../nodes/c551-recaudacion-por-autorizaciones-de-casetas-depositos-kioscos-y-espacios/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Para la Gestión 2025 se extrajeron los datos a través del SIGEP (Ingresos por Unidad Recaudadora y Concepto de Recaudación)

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c551-recaudacion-por-autorizaciones-de-casetas-depositos-kioscos-y-espacios/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=551&o=c`, API `GET cuadro/551`).
