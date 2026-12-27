---
type: Dataset
title: MINUTAS ELABORADAS SEGÚN TIPO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: MINUTAS ELABORADAS SEGÚN TIPO, 2010 - 2021 (p) ((En
  número)). Fuente: Despacho Alcalde Municipal - Dirección General de Asuntos Jurídicos.'
resource: /nodes/c13-minutas-elaboradas-segun-tipo/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c13-minutas-elaboradas-segun-tipo/datapackage.yaml
  title: Contrato Frictionless Data Package de MINUTAS ELABORADAS SEGÚN TIPO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=13&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=13
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c13-minutas-elaboradas-segun-tipo/datapackage.yaml
    sha256: 52aa8104b584951cef05f47128e8edd49428732b4c48925d737f1338d62c22ea
  distributions:
  - path: /nodes/c13-minutas-elaboradas-segun-tipo/data.csv
    sha256: 579c1ca983b95971f263ff7abb7c885a0315c4c374c7e714274e8d2aa3c92b8b
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# MINUTAS ELABORADAS SEGÚN TIPO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: MINUTAS ELABORADAS SEGÚN TIPO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `13` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Despacho Alcalde Municipal - Dirección General de Asuntos Jurídicos
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-24T20:23:27.235Z`
- **Registros extraídos:** 48 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c13-minutas-elaboradas-segun-tipo/datapackage.yaml) y [`data.csv`](../nodes/c13-minutas-elaboradas-segun-tipo/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Contratos, modificatorios y otros
- (2) Hace referencia a las minutas de transferencia forzosa por expropiación

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c13-minutas-elaboradas-segun-tipo/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=13&o=c`, API `GET cuadro/13`).
