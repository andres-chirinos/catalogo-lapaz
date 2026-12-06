---
type: Dataset
title: RECAUDACIÓN POR CONCEPTO DE CERTIFICACIONES CATASTRALES OTORGADAS POR MES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RECAUDACIÓN POR CONCEPTO DE CERTIFICACIONES CATASTRALES
  OTORGADAS, 2010 - 2021 (p) ((En número de casos y en bolivianos)). Fuente: Secretaría Municipal de Planificación
  - Autoridad Catastral Municipal.'
resource: /nodes/c351-recaudacion-por-concepto-de-certificaciones-catastrales-otorgadas-por/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c351-recaudacion-por-concepto-de-certificaciones-catastrales-otorgadas-por/datapackage.yaml
  title: Contrato Frictionless Data Package de RECAUDACIÓN POR CONCEPTO DE CERTIFICACIONES CATASTRALES
    OTORGADAS POR MES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=351&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=351
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c351-recaudacion-por-concepto-de-certificaciones-catastrales-otorgadas-por/datapackage.yaml
    sha256: 6c9ee5d1651b934c0db7b55a6728b40c8211c71197b1b180d9373fdfd83d18bf
  distributions:
  - path: /nodes/c351-recaudacion-por-concepto-de-certificaciones-catastrales-otorgadas-por/data.csv
    sha256: d61b1aa25fca15a8eef3b3bd3c87a7a443cf5e2a92ea21c8a126591c249b1052
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# RECAUDACIÓN POR CONCEPTO DE CERTIFICACIONES CATASTRALES OTORGADAS POR MES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RECAUDACIÓN POR CONCEPTO DE CERTIFICACIONES CATASTRALES OTORGADAS, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `351` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Autoridad Catastral Municipal
- **Unidad de medida:** (En número de casos y en bolivianos)
- **Última actualización SIT:** `2026-09-08T19:20:47.114Z`
- **Registros extraídos:** 384 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c351-recaudacion-por-concepto-de-certificaciones-catastrales-otorgadas-por/datapackage.yaml) y [`data.csv`](../nodes/c351-recaudacion-por-concepto-de-certificaciones-catastrales-otorgadas-por/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: La información mostrada en este cuadro fue generada a través del Sistema IFACTURAS V2.0 y GENESIS
- Nota 2: Para la gestión 2017 se considera como fuente de información el Subsistema de Soporte Gerencial - RUAT "Ingresos acumulados por ítem de recaudación - Formulario Único Municipal"
- Nota 3: Se consideran todas las certificaciones emitidas a propiedad horizontal, propiedad unifamiliar y terrenos

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c351-recaudacion-por-concepto-de-certificaciones-catastrales-otorgadas-por/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=351&o=c`, API `GET cuadro/351`).
