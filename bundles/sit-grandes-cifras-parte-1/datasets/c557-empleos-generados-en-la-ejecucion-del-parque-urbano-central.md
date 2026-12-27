---
type: Dataset
title: EMPLEOS GENERADOS EN LA EJECUCIÓN DEL PARQUE URBANO CENTRAL
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: EMPLEOS GENERADOS EN LA EJECUCIÓN DEL PARQUE URBANO
  CENTRAL, 2010 - 2021 (p) ((En número)). Fuente: Empresa Municipal de Áreas Verdes, Parques y Forestación.'
resource: /nodes/c557-empleos-generados-en-la-ejecucion-del-parque-urbano-central/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c557-empleos-generados-en-la-ejecucion-del-parque-urbano-central/datapackage.yaml
  title: Contrato Frictionless Data Package de EMPLEOS GENERADOS EN LA EJECUCIÓN DEL PARQUE URBANO CENTRAL
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=557&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=557
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c557-empleos-generados-en-la-ejecucion-del-parque-urbano-central/datapackage.yaml
    sha256: 471f16627c76b61ea23ad28f4b8979a8e9de2d879ae78e735363ce21273c41df
  distributions:
  - path: /nodes/c557-empleos-generados-en-la-ejecucion-del-parque-urbano-central/data.csv
    sha256: 2e4eabc41268422df2ec03f612cd3c02901bc96a858e797c8897874ffcb908a3
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# EMPLEOS GENERADOS EN LA EJECUCIÓN DEL PARQUE URBANO CENTRAL

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: EMPLEOS GENERADOS EN LA EJECUCIÓN DEL PARQUE URBANO CENTRAL, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `557` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Empresa Municipal de Áreas Verdes, Parques y Forestación
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-21T20:49:23.599Z`
- **Registros extraídos:** 16 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c557-empleos-generados-en-la-ejecucion-del-parque-urbano-central/datapackage.yaml) y [`data.csv`](../nodes/c557-empleos-generados-en-la-ejecucion-del-parque-urbano-central/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Desde enero al 1 de julio de 2015 se cerró el Archivo del Parque Urbano Central
- (1) Desde el segundo semestre de la gestión 2015 a la 2019, se ha contado con personal reducido para la atención de servicios, canchas y parqueos

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c557-empleos-generados-en-la-ejecucion-del-parque-urbano-central/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=557&o=c`, API `GET cuadro/557`).
