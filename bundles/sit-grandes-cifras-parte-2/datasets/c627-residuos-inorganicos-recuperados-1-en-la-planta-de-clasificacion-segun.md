---
type: Dataset
title: RESIDUOS INORGÁNICOS RECUPERADOS (1) EN LA PLANTA DE CLASIFICACIÓN SEGÚN MES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RESIDUOS INORGÁNICOS RECUPERADOS EN LA PLANTA DE
  CLASIFICACIÓN SEGÚN MES, 2021 - 2023 (p) ((En toneladas)). Fuente: Autoridad Ambiental Municipal.'
resource: /nodes/c627-residuos-inorganicos-recuperados-1-en-la-planta-de-clasificacion-segun/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c627-residuos-inorganicos-recuperados-1-en-la-planta-de-clasificacion-segun/datapackage.yaml
  title: Contrato Frictionless Data Package de RESIDUOS INORGÁNICOS RECUPERADOS (1) EN LA PLANTA DE CLASIFICACIÓN
    SEGÚN MES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=627&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=627
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c627-residuos-inorganicos-recuperados-1-en-la-planta-de-clasificacion-segun/datapackage.yaml
    sha256: 3b5a42dad8c5a7dc53f8d760cb45255abb7e9844c147d21d3724811def17e398
  distributions:
  - path: /nodes/c627-residuos-inorganicos-recuperados-1-en-la-planta-de-clasificacion-segun/data.csv
    sha256: 7f63a9babc4a1bb1abbd68f53bb6a2b22ece4552c601d0acbd741c2c41573c52
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2021-01-01'
      end: '2025-12-31'
---

# RESIDUOS INORGÁNICOS RECUPERADOS (1) EN LA PLANTA DE CLASIFICACIÓN SEGÚN MES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RESIDUOS INORGÁNICOS RECUPERADOS EN LA PLANTA DE CLASIFICACIÓN SEGÚN MES, 2021 - 2023 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `627` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Autoridad Ambiental Municipal
- **Unidad de medida:** (En toneladas)
- **Última actualización SIT:** `2026-09-11T23:10:18.604Z`
- **Registros extraídos:** 300 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c627-residuos-inorganicos-recuperados-1-en-la-planta-de-clasificacion-segun/datapackage.yaml) y [`data.csv`](../nodes/c627-residuos-inorganicos-recuperados-1-en-la-planta-de-clasificacion-segun/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: La planta de clasificación inicia con las operaciones en 2021
- Nota 2: La planta sólo realiza la clasificación por tipología (Ej: tipo de plástico, color del material, etc.) de los residuos y su almacenamiento temporal
- (1) Recuperado: Hace referencia al material no contaminado que se recicla por una empresa operadora autorizada de tratamientos de residuos

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c627-residuos-inorganicos-recuperados-1-en-la-planta-de-clasificacion-segun/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=627&o=c`, API `GET cuadro/627`).
