---
type: Dataset
title: PERSONAS QUE PARTICIPARON EN PROCESOS DE SENSIBILIZACIÓN
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PERSONAS QUE PARTICIPARON EN PROCESOS DE SENSIBILIZACIÓN,
  2021 (p) ((En número de participantes)). Fuente: Secretaria Municipal de Desarrollo Humano -Dirección
  de Atención Social Integral –Unidad de Diversidades Sexuales.'
resource: /nodes/c126-personas-que-participaron-en-procesos-de-sensibilizacion/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c126-personas-que-participaron-en-procesos-de-sensibilizacion/datapackage.yaml
  title: Contrato Frictionless Data Package de PERSONAS QUE PARTICIPARON EN PROCESOS DE SENSIBILIZACIÓN
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=126&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=126
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c126-personas-que-participaron-en-procesos-de-sensibilizacion/datapackage.yaml
    sha256: 7c11995476074762957977f6acf2a9e796441ae6e09e378cfb2d3f18a06320aa
  distributions:
  - path: /nodes/c126-personas-que-participaron-en-procesos-de-sensibilizacion/data.csv
    sha256: 43325c75044c6f56d4a543f7f23f45952fc849af0c4ea60bbf018d3f1b996e90
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2021-01-01'
      end: '2021-12-31'
---

# PERSONAS QUE PARTICIPARON EN PROCESOS DE SENSIBILIZACIÓN

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PERSONAS QUE PARTICIPARON EN PROCESOS DE SENSIBILIZACIÓN, 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `126` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral –Unidad de Diversidades Sexuales
- **Unidad de medida:** (En número de participantes)
- **Última actualización SIT:** `2026-11-13T14:03:34.901Z`
- **Registros extraídos:** 29 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c126-personas-que-participaron-en-procesos-de-sensibilizacion/datapackage.yaml) y [`data.csv`](../nodes/c126-personas-que-participaron-en-procesos-de-sensibilizacion/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Para las gestiones 2023, 2024 y 2025 las actividades no fueron desagregadas por macrodistrito, debido a que las sesiones se desarrollan de forma virtual o en unidades organizacionales, careciendo de una ubicación territorial fija

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c126-personas-que-participaron-en-procesos-de-sensibilizacion/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=126&o=c`, API `GET cuadro/126`).
