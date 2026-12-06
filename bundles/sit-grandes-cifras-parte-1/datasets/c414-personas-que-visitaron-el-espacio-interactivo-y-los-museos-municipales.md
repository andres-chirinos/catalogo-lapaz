---
type: Dataset
title: PERSONAS QUE VISITARON EL ESPACIO INTERACTIVO Y LOS MUSEOS MUNICIPALES (1)
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PERSONAS QUE VISITARON EL ESPACIO INTERACTIVO Y LOS
  MUSEOS MUNICIPALES (1), 2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Culturas - Dirección
  de Espacios Culturales y Formación Cultural.'
resource: /nodes/c414-personas-que-visitaron-el-espacio-interactivo-y-los-museos-municipales/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c414-personas-que-visitaron-el-espacio-interactivo-y-los-museos-municipales/datapackage.yaml
  title: Contrato Frictionless Data Package de PERSONAS QUE VISITARON EL ESPACIO INTERACTIVO Y LOS MUSEOS
    MUNICIPALES (1)
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=414&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=414
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c414-personas-que-visitaron-el-espacio-interactivo-y-los-museos-municipales/datapackage.yaml
    sha256: 3d8ce3e766979c5bb157535067d6227515403c735d56cdbc7e869986c620fe74
  distributions:
  - path: /nodes/c414-personas-que-visitaron-el-espacio-interactivo-y-los-museos-municipales/data.csv
    sha256: ab774605897128245277c76789a61a9db9279e0421cfe686c5a38552ff32692d
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PERSONAS QUE VISITARON EL ESPACIO INTERACTIVO Y LOS MUSEOS MUNICIPALES (1)

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PERSONAS QUE VISITARON EL ESPACIO INTERACTIVO Y LOS MUSEOS MUNICIPALES (1), 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `414` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Culturas - Dirección de Espacios Culturales y Formación Cultural
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-10-06T20:14:17.669Z`
- **Registros extraídos:** 64 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c414-personas-que-visitaron-el-espacio-interactivo-y-los-museos-municipales/datapackage.yaml) y [`data.csv`](../nodes/c414-personas-que-visitaron-el-espacio-interactivo-y-los-museos-municipales/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Los datos mostrados no incluyen los Programas Especiales realizados en los Museos Municipales
- (2) El Complejo de Museos Calle Jaén comprende: Casa de Murillo, Litoral Boliviano, Metales Preciosos Precolombinos y Costumbrista "Juan de Vargas"
- (3) El Espacio Interactivo Memoria y Futuro "Pipiripi" fue inaugurado en Julio de 2011

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c414-personas-que-visitaron-el-espacio-interactivo-y-los-museos-municipales/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=414&o=c`, API `GET cuadro/414`).
