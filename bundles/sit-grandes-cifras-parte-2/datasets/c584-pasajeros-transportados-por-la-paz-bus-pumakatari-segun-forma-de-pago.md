---
type: Dataset
title: PASAJEROS TRANSPORTADOS POR "LA PAZ BUS - PUMAKATARI" SEGÚN FORMA DE PAGO
description: 'MUNICIPIO DE LA PAZ: PASAJEROS TRANSPORTADOS POR "LA PAZ BUS - PUMAKATARI" SEGÚN FORMA DE
  PAGO, 2014 - 2021 (p) ((En porcentaje)). Fuente: Servicio de Transporte Municipal.'
resource: /nodes/c584-pasajeros-transportados-por-la-paz-bus-pumakatari-segun-forma-de-pago/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c584-pasajeros-transportados-por-la-paz-bus-pumakatari-segun-forma-de-pago/datapackage.yaml
  title: Contrato Frictionless Data Package de PASAJEROS TRANSPORTADOS POR "LA PAZ BUS - PUMAKATARI" SEGÚN
    FORMA DE PAGO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=584&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=584
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c584-pasajeros-transportados-por-la-paz-bus-pumakatari-segun-forma-de-pago/datapackage.yaml
    sha256: 511cca39eef1ff794fd1f115efd878e5bb3adf577aa16494b59ee9bcaad86831
  distributions:
  - path: /nodes/c584-pasajeros-transportados-por-la-paz-bus-pumakatari-segun-forma-de-pago/data.csv
    sha256: c46d3143b8f9459b3d3af0eb58329c3268cb49fef4cae269a55a581245c6bfe2
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2014-01-01'
      end: '2025-12-31'
---

# PASAJEROS TRANSPORTADOS POR "LA PAZ BUS - PUMAKATARI" SEGÚN FORMA DE PAGO

MUNICIPIO DE LA PAZ: PASAJEROS TRANSPORTADOS POR "LA PAZ BUS - PUMAKATARI" SEGÚN FORMA DE PAGO, 2014 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `584` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Servicio de Transporte Municipal
- **Unidad de medida:** (En porcentaje)
- **Última actualización SIT:** `2026-09-11T20:42:55.187Z`
- **Registros extraídos:** 36 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c584-pasajeros-transportados-por-la-paz-bus-pumakatari-segun-forma-de-pago/datapackage.yaml) y [`data.csv`](../nodes/c584-pasajeros-transportados-por-la-paz-bus-pumakatari-segun-forma-de-pago/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Entre Abril y Mayo de 2020, el servicio en las 7 rutas regulares, fue suspendido en cumplimiento a las restricciones implementadas para la contención en el avance del Virus SARS COV-2 (COVID-19). Desde Junio el servicio retoma actividades aplicando un aforo máximo de personas dentro los buses, en procura de garantizar el distanciamiento social
- (2) En la gestión 2021, se registró los viajes efectuados en la noche de museos y feria del libro
- (3) En las gestiones 2022 y 2023, se registró los viajes efectuados en 8 Rutas vigentes del SETRAM y 2 Optimizaciones de Rutas (Incallojeta Sur e Irpavi Sur)

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c584-pasajeros-transportados-por-la-paz-bus-pumakatari-segun-forma-de-pago/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=584&o=c`, API `GET cuadro/584`).
