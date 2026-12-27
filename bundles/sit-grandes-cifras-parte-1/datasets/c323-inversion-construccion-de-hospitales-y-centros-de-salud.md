---
type: Dataset
title: INVERSIÓN CONSTRUCCIÓN DE HOSPITALES Y CENTROS DE SALUD
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN CONSTRUCCIÓN DE HOSPITALES Y CENTROS DE
  SALUD, 2010 - 2021 (p) ((En bolivianos)). Fuente: Secretaría Municipal de Planificación - Dirección
  de Investigación, Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal.'
resource: /nodes/c323-inversion-construccion-de-hospitales-y-centros-de-salud/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c323-inversion-construccion-de-hospitales-y-centros-de-salud/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN CONSTRUCCIÓN DE HOSPITALES Y CENTROS DE SALUD
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=323&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=323
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c323-inversion-construccion-de-hospitales-y-centros-de-salud/datapackage.yaml
    sha256: 90e8ca80d820ce9a988828811fcc2d79a49b6f8027f39060babf089b8cd97d80
  distributions:
  - path: /nodes/c323-inversion-construccion-de-hospitales-y-centros-de-salud/data.csv
    sha256: 1d4c8e0bde5175d5b1f6e5a97018d8e2ef4d39868784525b9e7621cafa2fa613
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INVERSIÓN CONSTRUCCIÓN DE HOSPITALES Y CENTROS DE SALUD

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN CONSTRUCCIÓN DE HOSPITALES Y CENTROS DE SALUD, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `323` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-11-12T22:21:38.287Z`
- **Registros extraídos:** 64 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c323-inversion-construccion-de-hospitales-y-centros-de-salud/datapackage.yaml) y [`data.csv`](../nodes/c323-inversion-construccion-de-hospitales-y-centros-de-salud/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Se considera el área línea base de inversión: Construcción - Refacción y Mantenimiento de Centros de Salud

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c323-inversion-construccion-de-hospitales-y-centros-de-salud/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=323&o=c`, API `GET cuadro/323`).
