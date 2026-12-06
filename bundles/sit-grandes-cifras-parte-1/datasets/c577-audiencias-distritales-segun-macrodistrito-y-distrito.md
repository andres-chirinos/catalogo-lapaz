---
type: Dataset
title: AUDIENCIAS DISTRITALES SEGÚN MACRODISTRITO Y DISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: AUDIENCIAS DISTRITALES SEGÚN MACRODISTRITO Y DISTRITO,
  2010 - 2021 (p) ((En número)). Fuente: Subalcaldías.'
resource: /nodes/c577-audiencias-distritales-segun-macrodistrito-y-distrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c577-audiencias-distritales-segun-macrodistrito-y-distrito/datapackage.yaml
  title: Contrato Frictionless Data Package de AUDIENCIAS DISTRITALES SEGÚN MACRODISTRITO Y DISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=577&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=577
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c577-audiencias-distritales-segun-macrodistrito-y-distrito/datapackage.yaml
    sha256: d3d3a1eff6e4b89ebc8b456e70ee4ef867f72b9a5dc093c61d01e8e07b3b123d
  distributions:
  - path: /nodes/c577-audiencias-distritales-segun-macrodistrito-y-distrito/data.csv
    sha256: fed815cba1685843beca0cccc42b655645017197079b10871a276194d126bba5
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# AUDIENCIAS DISTRITALES SEGÚN MACRODISTRITO Y DISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: AUDIENCIAS DISTRITALES SEGÚN MACRODISTRITO Y DISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `577` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Subalcaldías
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-11T21:08:57.240Z`
- **Registros extraídos:** 144 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c577-audiencias-distritales-segun-macrodistrito-y-distrito/datapackage.yaml) y [`data.csv`](../nodes/c577-audiencias-distritales-segun-macrodistrito-y-distrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Las Audiencias Distritales se refieren a las reuniones de coordinación con vecinos y la presencia del Alcalde
- (1) Durante la gestión 2019 no se realizaron audiencias distritales con el Alcalde debido a los conflictos de Octubre de 2019
- (2) Durante la gestión 2020 no se realizaron audiencias distritales con el Alcalde debido a la pandemia por COVID-19

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c577-audiencias-distritales-segun-macrodistrito-y-distrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=577&o=c`, API `GET cuadro/577`).
