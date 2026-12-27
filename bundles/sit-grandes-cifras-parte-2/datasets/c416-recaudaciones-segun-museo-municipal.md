---
type: Dataset
title: RECAUDACIONES SEGÚN MUSEO MUNICIPAL
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RECAUDACIONES SEGÚN MUSEO MUNICIPAL, 2010 - 2021
  (p) ((En bolivianos)). Fuente: Secretaría Municipal de Culturas - Dirección de Espacios Culturales y
  Formación Cultural.'
resource: /nodes/c416-recaudaciones-segun-museo-municipal/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c416-recaudaciones-segun-museo-municipal/datapackage.yaml
  title: Contrato Frictionless Data Package de RECAUDACIONES SEGÚN MUSEO MUNICIPAL
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=416&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=416
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c416-recaudaciones-segun-museo-municipal/datapackage.yaml
    sha256: e575312e40dd9737ec2868eba9538353acf408af4ac1046747b01e7314674216
  distributions:
  - path: /nodes/c416-recaudaciones-segun-museo-municipal/data.csv
    sha256: 71d4eaf41df938e42152dc45609b98368c6db75ce5345da03aa56b52dbbf7f59
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# RECAUDACIONES SEGÚN MUSEO MUNICIPAL

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RECAUDACIONES SEGÚN MUSEO MUNICIPAL, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `416` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Culturas - Dirección de Espacios Culturales y Formación Cultural
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-10-06T19:18:35.715Z`
- **Registros extraídos:** 96 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c416-recaudaciones-segun-museo-municipal/datapackage.yaml) y [`data.csv`](../nodes/c416-recaudaciones-segun-museo-municipal/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) El Complejo de Museos Calle Jaen comprende: Casa de Murillo, Litoral Boliviano, Metales Preciosos Precolombinos y Costumbrista "Juan de Vargas"
- (2) El Espacio Interactivo Memoria y Futuro 'Pipiripi' fue inaugurado en julio de 2011
- (3) Cobro por el Uso de Bienes Patrimoniales según la Ordenanza Municipal Nº 083/2013, incluye el cobro de alquiler de la Cafetería que se tiene en el Museo Costumbrista 'Juan de Vargas'
- (4) Cobro por el Uso de Bienes Patrimoniales según la Resolucion Ejecutiva Nº 442/2015 , incluye el cobro de alquiler de la Cafetería que se tiene en el Museo Costumbrista 'Juan de Vargas'

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c416-recaudaciones-segun-museo-municipal/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=416&o=c`, API `GET cuadro/416`).
