---
type: Dataset
title: PRODUCCIÓN DE PLANTINES SEGÚN TIPOLOGÍA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PRODUCCIÓN DE PLANTINES SEGÚN TIPOLOGÍA, 2010 - 2021
  (p) ((En número de plantines)). Fuente: Empresa Municipal de Áreas Verdes, Parques y Forestación.'
resource: /nodes/c555-produccion-de-plantines-segun-tipologia/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c555-produccion-de-plantines-segun-tipologia/datapackage.yaml
  title: Contrato Frictionless Data Package de PRODUCCIÓN DE PLANTINES SEGÚN TIPOLOGÍA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=555&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=555
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c555-produccion-de-plantines-segun-tipologia/datapackage.yaml
    sha256: dbce5016641b74ec9ca6a5a39dea97c9650811de581df23eb23530bd454be693
  distributions:
  - path: /nodes/c555-produccion-de-plantines-segun-tipologia/data.csv
    sha256: f812758288eefc66f0015aaf59db7a33f39ce3066d98f3859fe756d565adf85e
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PRODUCCIÓN DE PLANTINES SEGÚN TIPOLOGÍA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PRODUCCIÓN DE PLANTINES SEGÚN TIPOLOGÍA, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `555` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Empresa Municipal de Áreas Verdes, Parques y Forestación
- **Unidad de medida:** (En número de plantines)
- **Última actualización SIT:** `2026-09-21T20:47:25.698Z`
- **Registros extraídos:** 48 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c555-produccion-de-plantines-segun-tipologia/datapackage.yaml) y [`data.csv`](../nodes/c555-produccion-de-plantines-segun-tipologia/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) En la gestión 2019 la producción de plantines por tipología fue baja, por la escases de agua en la ciudad de La Paz en gestiones pasadas, se ha disminuido la producción en las diferentes tipologías de producción, se ha combinado los usos de texturas (piedras u otros materiales) en áreas verdes
- (2) En la gestión 2020 la producción por tipología ha sido la más baja en 10 años, debido a la pandemia no se contaba con el personal necesario para la producción de plantines debido a las restricciones realizadas por la cuarentena y el cierre temporal del vivero
- (3) En la gestión 2021 la producción por tipología fue menor, debido a que no existió mucha demanda de plantines por las diferentes Unidades de Operaciones (Mantenimiento y Construcciones) y la baja venta de plantas
- (4) En la gestión 2024, la producción por tipología se vio reducida debido a una riada de gran intensidad ocurrida en el mes de marzo, la cual arrasó con el vivero de Aranjuez. Como consecuencia, fue necesario realizar trabajos de reacondicionamiento en el área afectada, lo que provocó una pausa en las actividades productivas. La producción recién pudo reanudarse en el mes de agosto, una vez concluidas las labores de recuperación del vivero.
- (5) En la gestión 2025, el vivero de aranjuez tuvo un incremento importante en la producción, siendo las especies florales las que se producen más para el recambio en las áreas verdes del municipio de La Paz

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c555-produccion-de-plantines-segun-tipologia/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=555&o=c`, API `GET cuadro/555`).
