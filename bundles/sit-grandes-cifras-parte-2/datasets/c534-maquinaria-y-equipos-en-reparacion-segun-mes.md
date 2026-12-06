---
type: Dataset
title: MAQUINARIA Y EQUIPOS EN REPARACIÓN SEGÚN MES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: MAQUINARIA Y EQUIPOS EN REPARACIÓN SEGÚN MES, 2010
  - 2021 (p) ((En número)). Fuente: Entidad Descentralizada Municipal de Maquinaria y Equipo.'
resource: /nodes/c534-maquinaria-y-equipos-en-reparacion-segun-mes/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c534-maquinaria-y-equipos-en-reparacion-segun-mes/datapackage.yaml
  title: Contrato Frictionless Data Package de MAQUINARIA Y EQUIPOS EN REPARACIÓN SEGÚN MES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=534&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=534
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c534-maquinaria-y-equipos-en-reparacion-segun-mes/datapackage.yaml
    sha256: dd47f03fc15a54c9be60167f90d8975c4e4492b70a88fbc41045f6b54e09505e
  distributions:
  - path: /nodes/c534-maquinaria-y-equipos-en-reparacion-segun-mes/data.csv
    sha256: 08fd7d2d2cbfc06312998e37e8a8dad76b31e55bc14014f39a97ac1841ecfbc4
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# MAQUINARIA Y EQUIPOS EN REPARACIÓN SEGÚN MES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: MAQUINARIA Y EQUIPOS EN REPARACIÓN SEGÚN MES, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `534` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Entidad Descentralizada Municipal de Maquinaria y Equipo
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-11T15:25:10.181Z`
- **Registros extraídos:** 192 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c534-maquinaria-y-equipos-en-reparacion-segun-mes/datapackage.yaml) y [`data.csv`](../nodes/c534-maquinaria-y-equipos-en-reparacion-segun-mes/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- n.d.: No disponible
- Sin O.E.: Sin Operador Externo (no se tenía contrato suscrito con ninguna empresa)
- Nota 1: Desde mayo de 2018, la información es proporcionada por la Entidad Descentralizada Municipal de Maquinaria y Equipo (EDMME)

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c534-maquinaria-y-equipos-en-reparacion-segun-mes/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=534&o=c`, API `GET cuadro/534`).
