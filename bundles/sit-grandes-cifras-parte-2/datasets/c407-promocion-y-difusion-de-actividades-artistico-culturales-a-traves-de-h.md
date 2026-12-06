---
type: Dataset
title: PROMOCIÓN Y DIFUSIÓN DE ACTIVIDADES ARTÍSTICO CULTURALES A TRAVÉS DE HERRAMIENTAS COMUNICACIONALES
  MASIVAS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PROMOCIÓN Y DIFUSIÓN DE ACTIVIDADES ARTÍSTICO CULTURALES
  A TRAVÉS DE HERRAMIENTAS COMUNICACIONALES MASIVAS, 2010 - 2021 (p) ((En número)). Fuente: Secretaría
  Municipal de Culturas.'
resource: /nodes/c407-promocion-y-difusion-de-actividades-artistico-culturales-a-traves-de-h/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c407-promocion-y-difusion-de-actividades-artistico-culturales-a-traves-de-h/datapackage.yaml
  title: Contrato Frictionless Data Package de PROMOCIÓN Y DIFUSIÓN DE ACTIVIDADES ARTÍSTICO CULTURALES
    A TRAVÉS DE HERRAMIENTAS COMUNICACIONALES MASIVAS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=407&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=407
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c407-promocion-y-difusion-de-actividades-artistico-culturales-a-traves-de-h/datapackage.yaml
    sha256: a220cdc42394e6a2bad61b090c11024093b9a57bc82b01d2f339b7c8d10a9ae3
  distributions:
  - path: /nodes/c407-promocion-y-difusion-de-actividades-artistico-culturales-a-traves-de-h/data.csv
    sha256: 579eee4ebcadb36f1ce9a64e2f815fe15ae1bd978d4d4e411458bace93abcae9
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PROMOCIÓN Y DIFUSIÓN DE ACTIVIDADES ARTÍSTICO CULTURALES A TRAVÉS DE HERRAMIENTAS COMUNICACIONALES MASIVAS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PROMOCIÓN Y DIFUSIÓN DE ACTIVIDADES ARTÍSTICO CULTURALES A TRAVÉS DE HERRAMIENTAS COMUNICACIONALES MASIVAS, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `407` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Culturas
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-10-06T20:39:59.844Z`
- **Registros extraídos:** 656 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c407-promocion-y-difusion-de-actividades-artistico-culturales-a-traves-de-h/datapackage.yaml) y [`data.csv`](../nodes/c407-promocion-y-difusion-de-actividades-artistico-culturales-a-traves-de-h/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: En la gestión 2020 debido a la Pandemia, la mayoría de la actividades de cancelaron
- Nota 2: En la gestión 2021 los eventos: Agendas culturales y el programa de Fiestas Julias fueron desarrollados de forma virtual
- Nota 3: El descenso es causa de que en la gestión 2024 se realizó la impresión de hojas membretadas para uso institucional y en la gestión 2025 no se realizó esta acción

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c407-promocion-y-difusion-de-actividades-artistico-culturales-a-traves-de-h/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=407&o=c`, API `GET cuadro/407`).
