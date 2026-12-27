---
type: Dataset
title: VEHÍCULOS Y AUTOPARTES ROBADOS SEGÚN TIPO DE VEHÍCULO
description: 'DEPARTAMENTO DE LA PAZ: NÚMERO DE VEHÍCULOS Y AUTOPARTES ROBADOS SEGÚN TIPO DE VEHÍCULO,
  2010 - 2021 (p) ((En número de vehículos)). Fuente: Instituto Nacional de Estadística - Policía Boliviana.'
resource: /nodes/c266-vehiculos-y-autopartes-robados-segun-tipo-de-vehiculo/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c266-vehiculos-y-autopartes-robados-segun-tipo-de-vehiculo/datapackage.yaml
  title: Contrato Frictionless Data Package de VEHÍCULOS Y AUTOPARTES ROBADOS SEGÚN TIPO DE VEHÍCULO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=266&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=266
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c266-vehiculos-y-autopartes-robados-segun-tipo-de-vehiculo/datapackage.yaml
    sha256: 5dc63ad9e8f81fc49ce7b70020e802ab9478b14b6607ab064050455758bbacb4
  distributions:
  - path: /nodes/c266-vehiculos-y-autopartes-robados-segun-tipo-de-vehiculo/data.csv
    sha256: 9fbaf9e11a1a1407ddc7b105a62fec091ecb620790d54e18cb74e62fb45a49d3
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2024-12-31'
---

# VEHÍCULOS Y AUTOPARTES ROBADOS SEGÚN TIPO DE VEHÍCULO

DEPARTAMENTO DE LA PAZ: NÚMERO DE VEHÍCULOS Y AUTOPARTES ROBADOS SEGÚN TIPO DE VEHÍCULO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `266` (Capítulo 2: Información General)
- **Fuente institucional:** Instituto Nacional de Estadística - Policía Boliviana
- **Unidad de medida:** (En número de vehículos)
- **Última actualización SIT:** `2026-11-10T22:45:12.500Z`
- **Registros extraídos:** 30 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c266-vehiculos-y-autopartes-robados-segun-tipo-de-vehiculo/datapackage.yaml) y [`data.csv`](../nodes/c266-vehiculos-y-autopartes-robados-segun-tipo-de-vehiculo/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- OBSCD: Observatorio Boliviano de Seguridad Ciudadana y Lucha Contra las Drogas

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c266-vehiculos-y-autopartes-robados-segun-tipo-de-vehiculo/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=266&o=c`, API `GET cuadro/266`).
