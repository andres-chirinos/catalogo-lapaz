---
type: Dataset
title: EJECUCIÓN PRESUPUESTARIA DE GASTOS SEGÚN TIPO DE FONDO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: EJECUCIÓN PRESUPUESTARIA DE GASTOS SEGÚN TIPO DE
  FONDO, 2010 - 2021 (p) ((En bolivianos)). Fuente: Secretaría Municipal de Planificación - Dirección
  de Planificación Estratégica y Operaciones.'
resource: /nodes/c365-ejecucion-presupuestaria-de-gastos-segun-tipo-de-fondo/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c365-ejecucion-presupuestaria-de-gastos-segun-tipo-de-fondo/datapackage.yaml
  title: Contrato Frictionless Data Package de EJECUCIÓN PRESUPUESTARIA DE GASTOS SEGÚN TIPO DE FONDO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=365&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=365
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c365-ejecucion-presupuestaria-de-gastos-segun-tipo-de-fondo/datapackage.yaml
    sha256: 731790da2a3c0c0e294668aae49c64f5e49bca44ab9b609b552952ebce5ff755
  distributions:
  - path: /nodes/c365-ejecucion-presupuestaria-de-gastos-segun-tipo-de-fondo/data.csv
    sha256: dab281611b7de63ba6c92b6b438c430ed08a372a1684e751c0ba7c8bdb6b77f8
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# EJECUCIÓN PRESUPUESTARIA DE GASTOS SEGÚN TIPO DE FONDO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: EJECUCIÓN PRESUPUESTARIA DE GASTOS SEGÚN TIPO DE FONDO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `365` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Planificación Estratégica y Operaciones
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-06-19T18:41:23.124Z`
- **Registros extraídos:** 80 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c365-ejecucion-presupuestaria-de-gastos-segun-tipo-de-fondo/datapackage.yaml) y [`data.csv`](../nodes/c365-ejecucion-presupuestaria-de-gastos-segun-tipo-de-fondo/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c365-ejecucion-presupuestaria-de-gastos-segun-tipo-de-fondo/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=365&o=c`, API `GET cuadro/365`).
