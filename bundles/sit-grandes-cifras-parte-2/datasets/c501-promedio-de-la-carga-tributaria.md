---
type: Dataset
title: PROMEDIO DE LA CARGA TRIBUTARIA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PROMEDIO DE LA CARGA TRIBUTARIA, 2010 - 2021 (p)
  ((En bolivianos)). Fuente: Administración Tributaria Municipal.'
resource: /nodes/c501-promedio-de-la-carga-tributaria/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c501-promedio-de-la-carga-tributaria/datapackage.yaml
  title: Contrato Frictionless Data Package de PROMEDIO DE LA CARGA TRIBUTARIA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=501&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=501
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c501-promedio-de-la-carga-tributaria/datapackage.yaml
    sha256: 6afd085ae6c2892351c2718e5fad656bc0986d4ed4a3abeadd67bf42e1ed68c2
  distributions:
  - path: /nodes/c501-promedio-de-la-carga-tributaria/data.csv
    sha256: 15a1e834d678f132c8225395513e82cc5e2cd9f1881389f98753c1e386c53148
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PROMEDIO DE LA CARGA TRIBUTARIA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PROMEDIO DE LA CARGA TRIBUTARIA, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `501` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Administración Tributaria Municipal
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-09-21T15:57:42.952Z`
- **Registros extraídos:** 48 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c501-promedio-de-la-carga-tributaria/datapackage.yaml) y [`data.csv`](../nodes/c501-promedio-de-la-carga-tributaria/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Carga tributaria se define como el Ingreso Fiscal de la Gestión sobre el Presupuesto Anual
- Nota 2: Cuadro de comportamiento de ingresos corrientes al 31 de Diciembre de las gestiones

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c501-promedio-de-la-carga-tributaria/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=501&o=c`, API `GET cuadro/501`).
