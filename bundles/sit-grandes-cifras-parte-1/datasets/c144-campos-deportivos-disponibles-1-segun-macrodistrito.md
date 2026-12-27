---
type: Dataset
title: CAMPOS DEPORTIVOS DISPONIBLES (1) SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CAMPOS DEPORTIVOS DISPONIBLES (1) SEGÚN MACRODISTRITO,
  2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Desarrollo Humano - Dirección de Salud
  y Deportes.'
resource: /nodes/c144-campos-deportivos-disponibles-1-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c144-campos-deportivos-disponibles-1-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de CAMPOS DEPORTIVOS DISPONIBLES (1) SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=144&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=144
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c144-campos-deportivos-disponibles-1-segun-macrodistrito/datapackage.yaml
    sha256: 8e9c20a3fa7b36d193333435070639306135bdc33bc830d138856866a652fe32
  distributions:
  - path: /nodes/c144-campos-deportivos-disponibles-1-segun-macrodistrito/data.csv
    sha256: 805d52c6cb7898d0cc68d61a504cfb501944a830037c76e9e4af27ee37d0424a
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CAMPOS DEPORTIVOS DISPONIBLES (1) SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CAMPOS DEPORTIVOS DISPONIBLES (1) SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `144` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-05-21T16:14:30.583Z`
- **Registros extraídos:** 144 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c144-campos-deportivos-disponibles-1-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c144-campos-deportivos-disponibles-1-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: La información fue elaborada en base a los informes remitidos de las Subalcaldías a la Dirección de Deportes
- Nota 2: En el Macrodistrito Sur se demolió un campo deportivo de paleta frontón la gestión 2011
- Nota 3: En el Macrodistrito Cotahuma se otorgó el espacio para las instalaciones del Teleférico Amarillo (Reporte Diciembre 2015 Subalcaldia Cotahuma)
- (1) Los datos obtenidos corresponden a un conteo general de campos deportivos existentes en el Municipio de La Paz

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c144-campos-deportivos-disponibles-1-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=144&o=c`, API `GET cuadro/144`).
