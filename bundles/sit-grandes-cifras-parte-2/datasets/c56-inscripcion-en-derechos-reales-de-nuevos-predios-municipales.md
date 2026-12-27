---
type: Dataset
title: INSCRIPCIÓN EN DERECHOS REALES DE NUEVOS PREDIOS MUNICIPALES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INSCRIPCIÓN EN DERECHOS REALES DE NUEVOS PREDIOS
  MUNICIPALES, 2010 - 2021 (p) ((En número)). Fuente: Despacho Alcalde Municipal - Dirección General de
  Asuntos Jurídicos.'
resource: /nodes/c56-inscripcion-en-derechos-reales-de-nuevos-predios-municipales/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c56-inscripcion-en-derechos-reales-de-nuevos-predios-municipales/datapackage.yaml
  title: Contrato Frictionless Data Package de INSCRIPCIÓN EN DERECHOS REALES DE NUEVOS PREDIOS MUNICIPALES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=56&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=56
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c56-inscripcion-en-derechos-reales-de-nuevos-predios-municipales/datapackage.yaml
    sha256: 624a2f4c993e8ecdf1437f0e08d7bb998f9ea32e4a8126d975cfb9380ead08d6
  distributions:
  - path: /nodes/c56-inscripcion-en-derechos-reales-de-nuevos-predios-municipales/data.csv
    sha256: ffbb3e2cfcf234f1b91a0359f3670ff7ea2d3e5df92b76cb2897ac46242ba4c2
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INSCRIPCIÓN EN DERECHOS REALES DE NUEVOS PREDIOS MUNICIPALES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INSCRIPCIÓN EN DERECHOS REALES DE NUEVOS PREDIOS MUNICIPALES, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `56` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Despacho Alcalde Municipal - Dirección General de Asuntos Jurídicos
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-24T20:26:45.641Z`
- **Registros extraídos:** 16 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c56-inscripcion-en-derechos-reales-de-nuevos-predios-municipales/datapackage.yaml) y [`data.csv`](../nodes/c56-inscripcion-en-derechos-reales-de-nuevos-predios-municipales/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c56-inscripcion-en-derechos-reales-de-nuevos-predios-municipales/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=56&o=c`, API `GET cuadro/56`).
