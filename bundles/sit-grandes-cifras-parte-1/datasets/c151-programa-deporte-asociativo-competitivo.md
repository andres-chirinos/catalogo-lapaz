---
type: Dataset
title: PROGRAMA DEPORTE ASOCIATIVO COMPETITIVO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PROGRAMA DEPORTE ASOCIATIVO COMPETITIVO, 2010 - 2021
  (p) ((En número de actividades y personas)). Fuente: Secretaría Municipal de Desarrollo Humano - Dirección
  de Salud y Deportes.'
resource: /nodes/c151-programa-deporte-asociativo-competitivo/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c151-programa-deporte-asociativo-competitivo/datapackage.yaml
  title: Contrato Frictionless Data Package de PROGRAMA DEPORTE ASOCIATIVO COMPETITIVO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=151&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=151
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c151-programa-deporte-asociativo-competitivo/datapackage.yaml
    sha256: 3ab64c037acf90b836ea52580fc2f53a3be4a8326fbd530136c79ee196a9fb46
  distributions:
  - path: /nodes/c151-programa-deporte-asociativo-competitivo/data.csv
    sha256: 2227165302efe7221836c4e8d763a9f8572cb7349554cdd7b4f27dad775cc038
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PROGRAMA DEPORTE ASOCIATIVO COMPETITIVO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PROGRAMA DEPORTE ASOCIATIVO COMPETITIVO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `151` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes
- **Unidad de medida:** (En número de actividades y personas)
- **Última actualización SIT:** `2026-05-21T16:37:43.607Z`
- **Registros extraídos:** 64 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c151-programa-deporte-asociativo-competitivo/datapackage.yaml) y [`data.csv`](../nodes/c151-programa-deporte-asociativo-competitivo/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: En la gestión 2013 se incrementó el apoyo a las Asociaciones, si bien se mantuvo el número de asociaciones beneficiadas, el aumento o disminución en la población beneficiada se debe a que los requerimientos de las asociaciones no dependen de la Dirección, sino de cada Asociación Deportiva
- Nota 2: Se incorpora la actividad Reconocimineto a Deportistas Destacados del Municipio de La Paz respaldada mediante Ley Municipal autonomica Nº 142 promulgada el 28 de julio de 2015

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c151-programa-deporte-asociativo-competitivo/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=151&o=c`, API `GET cuadro/151`).
