---
type: Dataset
title: INVERSIÓN REALIZADA EN OBRAS DE INFRAESTRUCTURA DEPORTIVA SEGÚN MACRODISTRITO Y DISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN REALIZADA EN OBRAS DE INFRAESTRUCTURA DEPORTIVA
  SEGÚN MACRODISTRITO Y DISTRITO, 2010 - 2021 (p) ((En bolivianos)). Fuente: Secretaría Municipal de Desarrollo
  Humano - Dirección de Salud y Deportes.'
resource: /nodes/c143-inversion-realizada-en-obras-de-infraestructura-deportiva-segun-macrod/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c143-inversion-realizada-en-obras-de-infraestructura-deportiva-segun-macrod/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN REALIZADA EN OBRAS DE INFRAESTRUCTURA DEPORTIVA
    SEGÚN MACRODISTRITO Y DISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=143&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=143
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c143-inversion-realizada-en-obras-de-infraestructura-deportiva-segun-macrod/datapackage.yaml
    sha256: d845e0ba0b45121f8a0f5cdad911668b8df24165c47aed31dbe8c11822a3f021
  distributions:
  - path: /nodes/c143-inversion-realizada-en-obras-de-infraestructura-deportiva-segun-macrod/data.csv
    sha256: 61b43257a461b6389003a22103c40e4a8d573bb72eef290342d852c9e4f51c6f
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INVERSIÓN REALIZADA EN OBRAS DE INFRAESTRUCTURA DEPORTIVA SEGÚN MACRODISTRITO Y DISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN REALIZADA EN OBRAS DE INFRAESTRUCTURA DEPORTIVA SEGÚN MACRODISTRITO Y DISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `143` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-05-21T16:11:06.578Z`
- **Registros extraídos:** 480 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c143-inversion-realizada-en-obras-de-infraestructura-deportiva-segun-macrod/datapackage.yaml) y [`data.csv`](../nodes/c143-inversion-realizada-en-obras-de-infraestructura-deportiva-segun-macrod/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Los datos de inversión realizada en obras de infraestructura deportiva según macro distrito y distrito corresponde a los 35 campos deportivos administrados por la Dirección de Deportes,
- Nota 2: Desde la gestión 2023 se considera para el reporte del cuadro, el presupuesto de inversión vigente.

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c143-inversion-realizada-en-obras-de-infraestructura-deportiva-segun-macrod/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=143&o=c`, API `GET cuadro/143`).
