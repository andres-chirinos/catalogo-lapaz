---
type: Dataset
title: RECURSOS DE COPARTICIPACIÓN TRIBUTARIA SEGÚN GOBIERNO AUTÓNOMO MUNICIPAL DE CIUDADES CAPITALES
  MÁS EL ALTO
description: 'BOLIVIA: RECURSOS DE COPARTICIPACIÓN TRIBUTARIA SEGÚN GOBIERNO AUTÓNOMO MUNICIPAL, 2010
  - 2021 ((En millones de bolivianos)). Fuente: Ministerio de Economía y Finanzas Públicas.'
resource: /nodes/c258-recursos-de-coparticipacion-tributaria-segun-gobierno-autonomo-municip/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c258-recursos-de-coparticipacion-tributaria-segun-gobierno-autonomo-municip/datapackage.yaml
  title: Contrato Frictionless Data Package de RECURSOS DE COPARTICIPACIÓN TRIBUTARIA SEGÚN GOBIERNO AUTÓNOMO
    MUNICIPAL DE CIUDADES CAPITALES MÁS EL ALTO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=258&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=258
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c258-recursos-de-coparticipacion-tributaria-segun-gobierno-autonomo-municip/datapackage.yaml
    sha256: c5b50b097b4125e688a33120c285fe6107742ad1f123b91a3974ab82b040780c
  distributions:
  - path: /nodes/c258-recursos-de-coparticipacion-tributaria-segun-gobierno-autonomo-municip/data.csv
    sha256: d6672f4efff8c16638623ff6fddbf8426236f6c53179a944fd9a6c6015b26648
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2024-12-31'
---

# RECURSOS DE COPARTICIPACIÓN TRIBUTARIA SEGÚN GOBIERNO AUTÓNOMO MUNICIPAL DE CIUDADES CAPITALES MÁS EL ALTO

BOLIVIA: RECURSOS DE COPARTICIPACIÓN TRIBUTARIA SEGÚN GOBIERNO AUTÓNOMO MUNICIPAL, 2010 - 2021.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `258` (Capítulo 2: Información General)
- **Fuente institucional:** Ministerio de Economía y Finanzas Públicas
- **Unidad de medida:** (En millones de bolivianos)
- **Última actualización SIT:** `2025-08-14T15:48:05.041Z`
- **Registros extraídos:** 180 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c258-recursos-de-coparticipacion-tributaria-segun-gobierno-autonomo-municip/datapackage.yaml) y [`data.csv`](../nodes/c258-recursos-de-coparticipacion-tributaria-segun-gobierno-autonomo-municip/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c258-recursos-de-coparticipacion-tributaria-segun-gobierno-autonomo-municip/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=258&o=c`, API `GET cuadro/258`).
