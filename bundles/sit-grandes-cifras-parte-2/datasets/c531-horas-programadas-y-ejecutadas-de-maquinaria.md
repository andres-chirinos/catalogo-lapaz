---
type: Dataset
title: HORAS PROGRAMADAS Y EJECUTADAS DE MAQUINARIA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CANTIDAD DE HORAS PROGRAMADAS Y EJECUTADAS DE MAQUINARIA
  SEGÚN GESTIÓN, 2010 - 2021 (p) ((En número de horas)). Fuente: Entidad Descentralizada Municipal de
  Maquinaria y Equipo.'
resource: /nodes/c531-horas-programadas-y-ejecutadas-de-maquinaria/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c531-horas-programadas-y-ejecutadas-de-maquinaria/datapackage.yaml
  title: Contrato Frictionless Data Package de HORAS PROGRAMADAS Y EJECUTADAS DE MAQUINARIA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=531&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=531
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c531-horas-programadas-y-ejecutadas-de-maquinaria/datapackage.yaml
    sha256: 104481051d37637b96ad2610b405aa3ffc29904ae77fffbe0d019e62e9facf54
  distributions:
  - path: /nodes/c531-horas-programadas-y-ejecutadas-de-maquinaria/data.csv
    sha256: 248fece387b12a4c9333e46f12dbdefc89feed39152315ea1c1b7dd78d62a60c
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# HORAS PROGRAMADAS Y EJECUTADAS DE MAQUINARIA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CANTIDAD DE HORAS PROGRAMADAS Y EJECUTADAS DE MAQUINARIA SEGÚN GESTIÓN, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `531` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Entidad Descentralizada Municipal de Maquinaria y Equipo
- **Unidad de medida:** (En número de horas)
- **Última actualización SIT:** `2026-09-11T15:23:57.943Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c531-horas-programadas-y-ejecutadas-de-maquinaria/datapackage.yaml) y [`data.csv`](../nodes/c531-horas-programadas-y-ejecutadas-de-maquinaria/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Datos proporcionados por la Entidad Descentralizada Municipal de Maquinaria y Equipo (EDMME) desde que inició sus operaciones en 1 de mayo de 2018

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c531-horas-programadas-y-ejecutadas-de-maquinaria/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=531&o=c`, API `GET cuadro/531`).
