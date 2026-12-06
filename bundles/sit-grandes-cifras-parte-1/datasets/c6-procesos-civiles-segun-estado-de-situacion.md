---
type: Dataset
title: PROCESOS CIVILES SEGÚN ESTADO DE SITUACIÓN
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PROCESOS CIVILES SEGÚN ESTADO DE SITUACIÓN, 2010
  - 2021 (p) ((En número)). Fuente: Despacho Alcalde Municipal - Dirección General de Asuntos Jurídicos.'
resource: /nodes/c6-procesos-civiles-segun-estado-de-situacion/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c6-procesos-civiles-segun-estado-de-situacion/datapackage.yaml
  title: Contrato Frictionless Data Package de PROCESOS CIVILES SEGÚN ESTADO DE SITUACIÓN
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=6&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=6
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c6-procesos-civiles-segun-estado-de-situacion/datapackage.yaml
    sha256: f5d9525f8694e0f2995b4e8e3e0e526dfa1eced08a5d7022f0b00e677f9b2c62
  distributions:
  - path: /nodes/c6-procesos-civiles-segun-estado-de-situacion/data.csv
    sha256: a66afda4cdd30b950e5551f0615714e793db293ea6dd81c01f1d747ad4fd48ba
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PROCESOS CIVILES SEGÚN ESTADO DE SITUACIÓN

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PROCESOS CIVILES SEGÚN ESTADO DE SITUACIÓN, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `6` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Despacho Alcalde Municipal - Dirección General de Asuntos Jurídicos
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-24T20:03:08.325Z`
- **Registros extraídos:** 48 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c6-procesos-civiles-segun-estado-de-situacion/datapackage.yaml) y [`data.csv`](../nodes/c6-procesos-civiles-segun-estado-de-situacion/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: La resolución de los procesos jurídicos no tiene tiempo determinado
- (1) Información recabada del informe GAMLP-DGAJ Nº 004/2023

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c6-procesos-civiles-segun-estado-de-situacion/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=6&o=c`, API `GET cuadro/6`).
