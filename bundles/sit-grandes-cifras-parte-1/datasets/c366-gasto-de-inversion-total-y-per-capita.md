---
type: Dataset
title: GASTO DE INVERSIÓN TOTAL Y PER CÁPITA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: GASTO DE INVERSIÓN TOTAL Y PER CÁPITA SEGÚN GESTIÓN,
  2010 - 2021 ((En bolivianos y en dólares americanos)). Fuente: Secretaría Ejecutiva Municipal de Gestión
  Eficiente - Dirección de Finanzas.'
resource: /nodes/c366-gasto-de-inversion-total-y-per-capita/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c366-gasto-de-inversion-total-y-per-capita/datapackage.yaml
  title: Contrato Frictionless Data Package de GASTO DE INVERSIÓN TOTAL Y PER CÁPITA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=366&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=366
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c366-gasto-de-inversion-total-y-per-capita/datapackage.yaml
    sha256: b4406e967142d54df22534747b5693932c3fae4d8e9b604be2017c29f74964d1
  distributions:
  - path: /nodes/c366-gasto-de-inversion-total-y-per-capita/data.csv
    sha256: c8d99b59a2f39254aec93da74754428f7575336059880d10b674fc25addb761b
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# GASTO DE INVERSIÓN TOTAL Y PER CÁPITA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: GASTO DE INVERSIÓN TOTAL Y PER CÁPITA SEGÚN GESTIÓN, 2010 - 2021.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `366` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Ejecutiva Municipal de Gestión Eficiente - Dirección de Finanzas
- **Unidad de medida:** (En bolivianos y en dólares americanos)
- **Última actualización SIT:** `2026-09-15T15:35:13.325Z`
- **Registros extraídos:** 64 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c366-gasto-de-inversion-total-y-per-capita/datapackage.yaml) y [`data.csv`](../nodes/c366-gasto-de-inversion-total-y-per-capita/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Para los cálculos realizados se utilizaron los siguientes datos: Tipo de Cambio Bs6,96, Cantidad de Población del Municipio de La Paz en el 2025: 755.732 Habitantes (Base de Censo 2024)
- (2) La información fue extraída del Sistema de Gestión Pública (SIGEP) e Instituo Nacional de Estadistica (INE)

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c366-gasto-de-inversion-total-y-per-capita/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=366&o=c`, API `GET cuadro/366`).
