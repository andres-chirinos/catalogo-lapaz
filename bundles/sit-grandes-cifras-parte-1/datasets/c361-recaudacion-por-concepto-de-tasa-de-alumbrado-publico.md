---
type: Dataset
title: RECAUDACIÓN POR CONCEPTO DE TASA DE ALUMBRADO PÚBLICO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RECAUDACIÓN POR CONCEPTO DE TASA DE ALUMBRADO PÚBLICO,
  2010 - 2021 ((En bolivianos)). Fuente: Secretaría Ejecutiva Municipal de Gestión Eficiente - Dirección
  de Finanzas.'
resource: /nodes/c361-recaudacion-por-concepto-de-tasa-de-alumbrado-publico/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c361-recaudacion-por-concepto-de-tasa-de-alumbrado-publico/datapackage.yaml
  title: Contrato Frictionless Data Package de RECAUDACIÓN POR CONCEPTO DE TASA DE ALUMBRADO PÚBLICO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=361&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=361
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c361-recaudacion-por-concepto-de-tasa-de-alumbrado-publico/datapackage.yaml
    sha256: 72b4a3ee790af12c95f8d733aaa52675a31c556386174947be746380d3f50409
  distributions:
  - path: /nodes/c361-recaudacion-por-concepto-de-tasa-de-alumbrado-publico/data.csv
    sha256: ab9f3003a7def060a436eb04ebe7bb1a0dae662e5a6d2070462284d834272a0d
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# RECAUDACIÓN POR CONCEPTO DE TASA DE ALUMBRADO PÚBLICO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RECAUDACIÓN POR CONCEPTO DE TASA DE ALUMBRADO PÚBLICO, 2010 - 2021.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `361` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Ejecutiva Municipal de Gestión Eficiente - Dirección de Finanzas
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-09-15T15:14:46.121Z`
- **Registros extraídos:** 48 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c361-recaudacion-por-concepto-de-tasa-de-alumbrado-publico/datapackage.yaml) y [`data.csv`](../nodes/c361-recaudacion-por-concepto-de-tasa-de-alumbrado-publico/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Para el monto de recaudación neta por concepto de Tasa de Alumbrado Público, se toman en cuenta el total de montos de los meses de enero a diciembre reportados por los conceptos de recaudación de Tasa de Alumbrado Público y de la comisión por el servicio de cobranza
- (2) La información fue extraída del Sistema de Gestión Pública (SIGEP)

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c361-recaudacion-por-concepto-de-tasa-de-alumbrado-publico/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=361&o=c`, API `GET cuadro/361`).
