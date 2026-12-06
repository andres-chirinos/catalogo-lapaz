---
type: Dataset
title: REGULARIZACIÓN DE TRAZOS VIALES APROBADOS SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: REGULARIZACIÓN DE TRAZOS VIALES APROBADOS SEGÚN MACRODISTRITO,
  2010 - 2021 (p) ((En número de trámites)). Fuente: Secretaría Municipal de Planificación - Dirección
  de Desarrollo y Administración Territorial.'
resource: /nodes/c358-regularizacion-de-trazos-viales-aprobados-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c358-regularizacion-de-trazos-viales-aprobados-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de REGULARIZACIÓN DE TRAZOS VIALES APROBADOS SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=358&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=358
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c358-regularizacion-de-trazos-viales-aprobados-segun-macrodistrito/datapackage.yaml
    sha256: e3ee7f2f08c9fd1468b4ae358718915f2bd3698020f5917e35d198ad51f17c60
  distributions:
  - path: /nodes/c358-regularizacion-de-trazos-viales-aprobados-segun-macrodistrito/data.csv
    sha256: 6b7f8884e3dad9fa2bfa73b421b46fdee54bbc7eff1eb7676baaafb33dd399a4
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# REGULARIZACIÓN DE TRAZOS VIALES APROBADOS SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: REGULARIZACIÓN DE TRAZOS VIALES APROBADOS SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `358` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Desarrollo y Administración Territorial
- **Unidad de medida:** (En número de trámites)
- **Última actualización SIT:** `2026-04-06T19:07:01.368Z`
- **Registros extraídos:** 112 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c358-regularizacion-de-trazos-viales-aprobados-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c358-regularizacion-de-trazos-viales-aprobados-segun-macrodistrito/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c358-regularizacion-de-trazos-viales-aprobados-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=358&o=c`, API `GET cuadro/358`).
