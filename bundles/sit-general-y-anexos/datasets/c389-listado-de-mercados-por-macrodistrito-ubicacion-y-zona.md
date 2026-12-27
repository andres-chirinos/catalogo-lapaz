---
type: Dataset
title: LISTADO DE MERCADOS POR MACRODISTRITO, UBICACIÓN Y ZONA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: LISTADO DE MERCADOS POR MACRODISTRITO, UBICACIÓN
  Y ZONA, 2021 (p). Fuente: Despacho Alcalde Municipal - Dirección Municipal de Gobernabilidad.'
resource: /nodes/c389-listado-de-mercados-por-macrodistrito-ubicacion-y-zona/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-4
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c389-listado-de-mercados-por-macrodistrito-ubicacion-y-zona/datapackage.yaml
  title: Contrato Frictionless Data Package de LISTADO DE MERCADOS POR MACRODISTRITO, UBICACIÓN Y ZONA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=389&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=389
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c389-listado-de-mercados-por-macrodistrito-ubicacion-y-zona/datapackage.yaml
    sha256: 4d81e838f2cb6d473cf83323cad9c0d00fe20d8cb42f799a6f5021c3507b55d5
  distributions:
  - path: /nodes/c389-listado-de-mercados-por-macrodistrito-ubicacion-y-zona/data.csv
    sha256: 55d6e0eb6c196c538da7305b1d67675246c1446d42846bcf1be59db0d5e45b6c
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2021-01-01'
      end: '2021-12-31'
---

# LISTADO DE MERCADOS POR MACRODISTRITO, UBICACIÓN Y ZONA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: LISTADO DE MERCADOS POR MACRODISTRITO, UBICACIÓN Y ZONA, 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `389` (Capítulo 4: Anexos)
- **Fuente institucional:** Despacho Alcalde Municipal - Dirección Municipal de Gobernabilidad
- **Unidad de medida:** No especificada
- **Última actualización SIT:** `2026-09-07T18:32:59.837Z`
- **Registros extraídos:** 437 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c389-listado-de-mercados-por-macrodistrito-ubicacion-y-zona/datapackage.yaml) y [`data.csv`](../nodes/c389-listado-de-mercados-por-macrodistrito-ubicacion-y-zona/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Mercados Privados
- (2) La creación del nuevo Mercado Lanza absorbió a los mercados Lanza Central, Anexo Lanza, Lanza Altos (Merlan), Figueroa, Comedor Popular Lucio Pérez Velasco y Pasaje de las Flores

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c389-listado-de-mercados-por-macrodistrito-ubicacion-y-zona/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=389&o=c`, API `GET cuadro/389`).
