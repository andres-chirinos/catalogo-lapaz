---
type: Dataset
title: CANTIDAD DE PERSONAS ALBERGADAS SEGÚN GÉNERO POR REFUGIO TRANSITORIO DE INVIERNO Y NAVIDAD
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NÚMERO DE PERSONAS ALBERGADAS SEGÚN GÉNERO, REFUGIO
  TRANSITORIO DE INVIERNO Y NAVIDAD, MUNICIPIO DE LA PAZ, 2010 - 2021 (p) ((En número de personas)). Fuente:
  Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral -Unidad de Defensoría
  Municipal.'
resource: /nodes/c133-cantidad-de-personas-albergadas-segun-genero-por-refugio-transitorio-d/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c133-cantidad-de-personas-albergadas-segun-genero-por-refugio-transitorio-d/datapackage.yaml
  title: Contrato Frictionless Data Package de CANTIDAD DE PERSONAS ALBERGADAS SEGÚN GÉNERO POR REFUGIO
    TRANSITORIO DE INVIERNO Y NAVIDAD
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=133&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=133
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c133-cantidad-de-personas-albergadas-segun-genero-por-refugio-transitorio-d/datapackage.yaml
    sha256: 288aa732a3828b3e8d13381de79716bce04356283ae5e72799aa7c09e8ca9202
  distributions:
  - path: /nodes/c133-cantidad-de-personas-albergadas-segun-genero-por-refugio-transitorio-d/data.csv
    sha256: 9fe67dab1479bcc98e360fab27056ff85a41c7ddf8007095c415e0c349e33951
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CANTIDAD DE PERSONAS ALBERGADAS SEGÚN GÉNERO POR REFUGIO TRANSITORIO DE INVIERNO Y NAVIDAD

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NÚMERO DE PERSONAS ALBERGADAS SEGÚN GÉNERO, REFUGIO TRANSITORIO DE INVIERNO Y NAVIDAD, MUNICIPIO DE LA PAZ, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `133` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral -Unidad de Defensoría Municipal
- **Unidad de medida:** (En número de personas)
- **Última actualización SIT:** `2026-09-10T15:19:16.894Z`
- **Registros extraídos:** 96 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c133-cantidad-de-personas-albergadas-segun-genero-por-refugio-transitorio-d/datapackage.yaml) y [`data.csv`](../nodes/c133-cantidad-de-personas-albergadas-segun-genero-por-refugio-transitorio-d/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Refugio Transitorio de Invierno para Personas Migrantes
- Nota 2: Por Decreto Municipal Nº 14/2025 el 18 de junio de 2025, la administración de los albergues transitorios pasan a ser administradas por el personal de la Terminal de Buses La Paz, asumiendo la atención de Albergue Migrantes

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c133-cantidad-de-personas-albergadas-segun-genero-por-refugio-transitorio-d/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=133&o=c`, API `GET cuadro/133`).
