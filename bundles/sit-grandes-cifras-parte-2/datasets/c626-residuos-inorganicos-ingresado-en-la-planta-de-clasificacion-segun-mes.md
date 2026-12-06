---
type: Dataset
title: RESIDUOS INORGÁNICOS INGRESADO EN LA PLANTA DE CLASIFICACIÓN SEGÚN MES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RESIDUOS INORGÁNICOS INGRESADO EN LA PLANTA DE CLASIFICACIÓN
  SEGÚN MES, 2021 - 2023 (p) ((En toneladas)). Fuente: Secretaria Municipal de Gestión Ambiental - Dirección
  de Prevención y Control Ambiental.'
resource: /nodes/c626-residuos-inorganicos-ingresado-en-la-planta-de-clasificacion-segun-mes/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c626-residuos-inorganicos-ingresado-en-la-planta-de-clasificacion-segun-mes/datapackage.yaml
  title: Contrato Frictionless Data Package de RESIDUOS INORGÁNICOS INGRESADO EN LA PLANTA DE CLASIFICACIÓN
    SEGÚN MES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=626&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=626
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c626-residuos-inorganicos-ingresado-en-la-planta-de-clasificacion-segun-mes/datapackage.yaml
    sha256: db5e060959c9c7d7c64ba10b47a49545230c6982f665d621eae543b812d2a4a3
  distributions:
  - path: /nodes/c626-residuos-inorganicos-ingresado-en-la-planta-de-clasificacion-segun-mes/data.csv
    sha256: 51d860f6c5a59bb3cde7974ccb420a001691777abba8a4998aabc7866d7c35d1
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2021-01-01'
      end: '2025-12-31'
---

# RESIDUOS INORGÁNICOS INGRESADO EN LA PLANTA DE CLASIFICACIÓN SEGÚN MES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RESIDUOS INORGÁNICOS INGRESADO EN LA PLANTA DE CLASIFICACIÓN SEGÚN MES, 2021 - 2023 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `626` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Gestión Ambiental - Dirección de Prevención y Control Ambiental
- **Unidad de medida:** (En toneladas)
- **Última actualización SIT:** `2026-10-14T21:32:09.811Z`
- **Registros extraídos:** 300 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c626-residuos-inorganicos-ingresado-en-la-planta-de-clasificacion-segun-mes/datapackage.yaml) y [`data.csv`](../nodes/c626-residuos-inorganicos-ingresado-en-la-planta-de-clasificacion-segun-mes/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: La planta de clasificación incia con las operaciones en 2021
- Nota 2: La planta solo realiza la clasificación por tipología (Ej: tipo de plástico, color del material, etc.), de los residuos y su almacenamiento temporal
- Nota 3: Hace referecia al material recepcionado tanto del Sistema de Regulación y Supervisión Municipal (SIREMU), como de empresas particulares

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c626-residuos-inorganicos-ingresado-en-la-planta-de-clasificacion-segun-mes/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=626&o=c`, API `GET cuadro/626`).
