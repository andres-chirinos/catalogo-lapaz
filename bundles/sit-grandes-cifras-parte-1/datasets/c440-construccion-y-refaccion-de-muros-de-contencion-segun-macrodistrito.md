---
type: Dataset
title: CONSTRUCCIÓN Y REFACCIÓN DE MUROS DE CONTENCIÓN SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CONSTRUCCIÓN Y REFACCIÓN DE MUROS DE CONTENCIÓN SEGÚN
  MACRODISTRITO, 2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Planificación - Línea
  Base de Inversión Histórica.'
resource: /nodes/c440-construccion-y-refaccion-de-muros-de-contencion-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c440-construccion-y-refaccion-de-muros-de-contencion-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de CONSTRUCCIÓN Y REFACCIÓN DE MUROS DE CONTENCIÓN SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=440&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=440
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c440-construccion-y-refaccion-de-muros-de-contencion-segun-macrodistrito/datapackage.yaml
    sha256: f15d33ec05070ae64cb9bbdfa9e44c387ccd43691a3f8156d2b9be94c6b73f8f
  distributions:
  - path: /nodes/c440-construccion-y-refaccion-de-muros-de-contencion-segun-macrodistrito/data.csv
    sha256: 7e3be85707b3b319bd6b16b8d805b75cd194127db90e74c746537ea8c845a009
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CONSTRUCCIÓN Y REFACCIÓN DE MUROS DE CONTENCIÓN SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CONSTRUCCIÓN Y REFACCIÓN DE MUROS DE CONTENCIÓN SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `440` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Línea Base de Inversión Histórica
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-11-11T23:36:03.928Z`
- **Registros extraídos:** 144 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c440-construccion-y-refaccion-de-muros-de-contencion-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c440-construccion-y-refaccion-de-muros-de-contencion-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Desde la gestión 2011, adicionalmente se consideran proyectos ejecutados por las Subalcaldías
- Nota: Desde la gestión 2018, se considera la descripción de operación denominada Construcción y Refacción de Muros de Contención

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c440-construccion-y-refaccion-de-muros-de-contencion-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=440&o=c`, API `GET cuadro/440`).
