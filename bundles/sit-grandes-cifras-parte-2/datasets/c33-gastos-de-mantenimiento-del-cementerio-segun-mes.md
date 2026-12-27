---
type: Dataset
title: GASTOS DE MANTENIMIENTO DEL CEMENTERIO SEGÚN MES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: GASTOS DE MANTENIMIENTO DEL CEMENTERIO SEGÚN MES,
  2010 - 2021 (p) ((En bolivianos)). Fuente: Entidad Descentralizada Municipal de Cementerios de La Paz.'
resource: /nodes/c33-gastos-de-mantenimiento-del-cementerio-segun-mes/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c33-gastos-de-mantenimiento-del-cementerio-segun-mes/datapackage.yaml
  title: Contrato Frictionless Data Package de GASTOS DE MANTENIMIENTO DEL CEMENTERIO SEGÚN MES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=33&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=33
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c33-gastos-de-mantenimiento-del-cementerio-segun-mes/datapackage.yaml
    sha256: 377fa0e8987bed1026f0c074c3061a95b7f6ca8e4bc9ee32f975737af0bead84
  distributions:
  - path: /nodes/c33-gastos-de-mantenimiento-del-cementerio-segun-mes/data.csv
    sha256: 77051722eb5d6d602a97a080f4a6478798d77271d395739e80d5654c921302e9
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# GASTOS DE MANTENIMIENTO DEL CEMENTERIO SEGÚN MES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: GASTOS DE MANTENIMIENTO DEL CEMENTERIO SEGÚN MES, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `33` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Entidad Descentralizada Municipal de Cementerios de La Paz
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-11-13T13:18:18.055Z`
- **Registros extraídos:** 192 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c33-gastos-de-mantenimiento-del-cementerio-segun-mes/datapackage.yaml) y [`data.csv`](../nodes/c33-gastos-de-mantenimiento-del-cementerio-segun-mes/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: A partir de la gestión 2017 el monto referente al Mantenimiento del Cementerio General se redujo y a partir de la gestión 2019 se creó la Entidad Descentralizada Municipal de Cementerios de La Paz incrementando el presupuesto y su ejecución
- Nota 2: En la gestión 2025, la ejecución de mantenimiento e infraestructura del Cementerio General se incrementó debido a las intervenciones en los hornos crematorios (Bs 913.783,00), la construcción de salones velatorios (Bs 1.001.641,46) y la reconstrucción del Cuartel 140 (Bs 657.280,00).

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c33-gastos-de-mantenimiento-del-cementerio-segun-mes/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=33&o=c`, API `GET cuadro/33`).
