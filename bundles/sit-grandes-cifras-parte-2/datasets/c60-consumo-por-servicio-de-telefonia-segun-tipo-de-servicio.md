---
type: Dataset
title: CONSUMO POR SERVICIO DE TELEFONÍA SEGÚN TIPO DE SERVICIO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CONSUMO POR SERVICIO DE TELEFONÍA SEGÚN TIPO DE SERVICIO,
  2011 - 2021 (p) ((En bolivianos y número de líneas)). Fuente: Secretaría Municipal de Administración
  y Finanzas - Dirección de Administración General.'
resource: /nodes/c60-consumo-por-servicio-de-telefonia-segun-tipo-de-servicio/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c60-consumo-por-servicio-de-telefonia-segun-tipo-de-servicio/datapackage.yaml
  title: Contrato Frictionless Data Package de CONSUMO POR SERVICIO DE TELEFONÍA SEGÚN TIPO DE SERVICIO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=60&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=60
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c60-consumo-por-servicio-de-telefonia-segun-tipo-de-servicio/datapackage.yaml
    sha256: 221a74116f1b5ebc5d88d118c4316df600cc123f683527c7da864a67857643d9
  distributions:
  - path: /nodes/c60-consumo-por-servicio-de-telefonia-segun-tipo-de-servicio/data.csv
    sha256: 8ecab5382204bca51fb4c2468ed07cd9dafae2a99815b63a050e56b98ee1cbdf
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2011-01-01'
      end: '2021-12-31'
---

# CONSUMO POR SERVICIO DE TELEFONÍA SEGÚN TIPO DE SERVICIO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CONSUMO POR SERVICIO DE TELEFONÍA SEGÚN TIPO DE SERVICIO, 2011 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `60` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Administración y Finanzas - Dirección de Administración General
- **Unidad de medida:** (En bolivianos y número de líneas)
- **Última actualización SIT:** `2026-09-09T21:44:18.832Z`
- **Registros extraídos:** 97 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c60-consumo-por-servicio-de-telefonia-segun-tipo-de-servicio/datapackage.yaml) y [`data.csv`](../nodes/c60-consumo-por-servicio-de-telefonia-segun-tipo-de-servicio/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: COMTECO dejó de operar a partir del mes de febrero 2024

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c60-consumo-por-servicio-de-telefonia-segun-tipo-de-servicio/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=60&o=c`, API `GET cuadro/60`).
