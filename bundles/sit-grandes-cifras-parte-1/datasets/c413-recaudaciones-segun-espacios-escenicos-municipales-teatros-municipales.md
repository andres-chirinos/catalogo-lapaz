---
type: Dataset
title: RECAUDACIONES SEGÚN ESPACIOS ESCÉNICOS MUNICIPALES (TEATROS MUNICIPALES Y SALAS DE EXHIBICIÓN AUDIOVISUAL
  Y ESCÉNICA)
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RECAUDACIONES SEGÚN TEATRO MUNICIPAL, 2010 - 2021
  (p) ((En bolivianos)). Fuente: Secretaría Municipal de Culturas - Dirección de Espacios Culturales y
  Formación Cultural.'
resource: /nodes/c413-recaudaciones-segun-espacios-escenicos-municipales-teatros-municipales/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c413-recaudaciones-segun-espacios-escenicos-municipales-teatros-municipales/datapackage.yaml
  title: Contrato Frictionless Data Package de RECAUDACIONES SEGÚN ESPACIOS ESCÉNICOS MUNICIPALES (TEATROS
    MUNICIPALES Y SALAS DE EXHIBICIÓN AUDIOVISUAL Y ESCÉNICA)
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=413&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=413
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c413-recaudaciones-segun-espacios-escenicos-municipales-teatros-municipales/datapackage.yaml
    sha256: b35408c083672df203e0c7b25e12b9f6e14f019315708dac727405f06d3020c0
  distributions:
  - path: /nodes/c413-recaudaciones-segun-espacios-escenicos-municipales-teatros-municipales/data.csv
    sha256: 1b4a9704153775e94d892a53433346ab207dd43677fbbb60ed08e7baa7f795c6
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# RECAUDACIONES SEGÚN ESPACIOS ESCÉNICOS MUNICIPALES (TEATROS MUNICIPALES Y SALAS DE EXHIBICIÓN AUDIOVISUAL Y ESCÉNICA)

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RECAUDACIONES SEGÚN TEATRO MUNICIPAL, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `413` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Culturas - Dirección de Espacios Culturales y Formación Cultural
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-10-07T13:45:03.740Z`
- **Registros extraídos:** 80 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c413-recaudaciones-segun-espacios-escenicos-municipales-teatros-municipales/datapackage.yaml) y [`data.csv`](../nodes/c413-recaudaciones-segun-espacios-escenicos-municipales-teatros-municipales/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Los datos conisgnados en el presente cuadro se encuentran redondeados
- (1) El Teatro Municipal al Aire Libre 'Jaime Laredo Unzueta' pasó a administración de la Dirección de Espacios Culturales Municipales (DECM) a partir del 20 de julio de 2010

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c413-recaudaciones-segun-espacios-escenicos-municipales-teatros-municipales/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=413&o=c`, API `GET cuadro/413`).
