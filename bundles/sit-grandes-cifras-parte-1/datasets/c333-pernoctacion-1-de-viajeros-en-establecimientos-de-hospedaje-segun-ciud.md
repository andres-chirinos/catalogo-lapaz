---
type: Dataset
title: PERNOCTACIÓN (1) DE VIAJEROS EN ESTABLECIMIENTOS DE HOSPEDAJE, SEGÚN CIUDAD Y TIPO DE VIAJERO (2)
description: 'DEPARTAMENTO DE LA PAZ: PERNOCTACIÓN (1) DE VIAJEROS EN ESTABLECIMIENTOS DE HOSPEDAJE, SEGÚN
  CIUDAD Y TIPO DE VIAJERO (2), 2010 - 2021 (p) ((En número)). Fuente: Instituto Nacional de Estadística
  - Gobierno Autónomo Departamental - Cámara de Hotelería Departamental.'
resource: /nodes/c333-pernoctacion-1-de-viajeros-en-establecimientos-de-hospedaje-segun-ciud/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c333-pernoctacion-1-de-viajeros-en-establecimientos-de-hospedaje-segun-ciud/datapackage.yaml
  title: Contrato Frictionless Data Package de PERNOCTACIÓN (1) DE VIAJEROS EN ESTABLECIMIENTOS DE HOSPEDAJE,
    SEGÚN CIUDAD Y TIPO DE VIAJERO (2)
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=333&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=333
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c333-pernoctacion-1-de-viajeros-en-establecimientos-de-hospedaje-segun-ciud/datapackage.yaml
    sha256: ab1ac4f941b453fc53d34121d68fd5f2a282d73188461a9c241282b860aaad0b
  distributions:
  - path: /nodes/c333-pernoctacion-1-de-viajeros-en-establecimientos-de-hospedaje-segun-ciud/data.csv
    sha256: 618b88c089756caa99c4cb533037911a0f9374ea76af6c696c166c721dda06cb
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2021-12-31'
---

# PERNOCTACIÓN (1) DE VIAJEROS EN ESTABLECIMIENTOS DE HOSPEDAJE, SEGÚN CIUDAD Y TIPO DE VIAJERO (2)

DEPARTAMENTO DE LA PAZ: PERNOCTACIÓN (1) DE VIAJEROS EN ESTABLECIMIENTOS DE HOSPEDAJE, SEGÚN CIUDAD Y TIPO DE VIAJERO (2), 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `333` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Instituto Nacional de Estadística - Gobierno Autónomo Departamental - Cámara de Hotelería Departamental
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2023-05-18T13:24:29.174Z`
- **Registros extraídos:** 108 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c333-pernoctacion-1-de-viajeros-en-establecimientos-de-hospedaje-segun-ciud/datapackage.yaml) y [`data.csv`](../nodes/c333-pernoctacion-1-de-viajeros-en-establecimientos-de-hospedaje-segun-ciud/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) El pernocte de viajeros a Hospedajes, se refiere a que se quedan en los establecimientos por una noche
- (2) Corresponde a los Ingresos de viajeros registrados en establecimientos de hospedaje turístico de ciudades capitales y El Alto, en base a registros de las Direcciones de Turismo - Gobiernos Autónomos Departamentales

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c333-pernoctacion-1-de-viajeros-en-establecimientos-de-hospedaje-segun-ciud/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=333&o=c`, API `GET cuadro/333`).
