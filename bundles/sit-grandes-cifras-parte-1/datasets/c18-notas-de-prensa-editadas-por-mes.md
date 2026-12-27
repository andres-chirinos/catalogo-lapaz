---
type: Dataset
title: NOTAS DE PRENSA EDITADAS POR MES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NOTAS DE PRENSA EDITADAS POR AÑO SEGÚN MES, 2010
  - 2021 (p) ((En número)). Fuente: Despacho Alcalde Municipal - Dirección de Comunicación.'
resource: /nodes/c18-notas-de-prensa-editadas-por-mes/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c18-notas-de-prensa-editadas-por-mes/datapackage.yaml
  title: Contrato Frictionless Data Package de NOTAS DE PRENSA EDITADAS POR MES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=18&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=18
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c18-notas-de-prensa-editadas-por-mes/datapackage.yaml
    sha256: b6af441f0fe1f7d2e26fb19829b01d2e70008a76e47be5e383bd3c85d11070ef
  distributions:
  - path: /nodes/c18-notas-de-prensa-editadas-por-mes/data.csv
    sha256: 41d9f5968aa3e2fed850c1403df948adfc50d1cdcf0f0116d7fb8cbe57e5007f
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# NOTAS DE PRENSA EDITADAS POR MES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NOTAS DE PRENSA EDITADAS POR AÑO SEGÚN MES, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `18` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Despacho Alcalde Municipal - Dirección de Comunicación
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-11T22:16:17.771Z`
- **Registros extraídos:** 192 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c18-notas-de-prensa-editadas-por-mes/datapackage.yaml) y [`data.csv`](../nodes/c18-notas-de-prensa-editadas-por-mes/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Todas las notas de prensa escritas son publicadas vía Internet
- Nota 2: Los datos presentados para la gestión 2015, corresponden al periodo 31 de mayo - 31 de diciembre 2015. No se cuenta con registro alguno de la gestión en el periodo de transición municipal
- s.d: Sin dato

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c18-notas-de-prensa-editadas-por-mes/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=18&o=c`, API `GET cuadro/18`).
