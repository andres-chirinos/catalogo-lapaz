---
type: Dataset
title: CANTIDAD PROMEDIO DE RACIONES DE DESAYUNO ESCOLAR DISTRIBUIDAS AL DÍA SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NÚMERO PROMEDIO DE RACIONES DE DESAYUNO ESCOLAR DISTRIBUIDAS
  AL DÍA SEGÚN MACRODISTRITO, 2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Desarrollo
  Humano - Dirección de Educación.'
resource: /nodes/c82-cantidad-promedio-de-raciones-de-desayuno-escolar-distribuidas-al-dia-s/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c82-cantidad-promedio-de-raciones-de-desayuno-escolar-distribuidas-al-dia-s/datapackage.yaml
  title: Contrato Frictionless Data Package de CANTIDAD PROMEDIO DE RACIONES DE DESAYUNO ESCOLAR DISTRIBUIDAS
    AL DÍA SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=82&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=82
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c82-cantidad-promedio-de-raciones-de-desayuno-escolar-distribuidas-al-dia-s/datapackage.yaml
    sha256: 78cc9b539cb1b22407f30db8b2fda6b9e6bf8da3c884741dfa3a2553476a64e3
  distributions:
  - path: /nodes/c82-cantidad-promedio-de-raciones-de-desayuno-escolar-distribuidas-al-dia-s/data.csv
    sha256: 96d376bbc82e109a6cc6a34e7c277c34cf8e3c8ddc4148114ccfcae465f6ae7e
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CANTIDAD PROMEDIO DE RACIONES DE DESAYUNO ESCOLAR DISTRIBUIDAS AL DÍA SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NÚMERO PROMEDIO DE RACIONES DE DESAYUNO ESCOLAR DISTRIBUIDAS AL DÍA SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `82` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Educación
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-10-23T21:27:48.954Z`
- **Registros extraídos:** 112 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c82-cantidad-promedio-de-raciones-de-desayuno-escolar-distribuidas-al-dia-s/datapackage.yaml) y [`data.csv`](../nodes/c82-cantidad-promedio-de-raciones-de-desayuno-escolar-distribuidas-al-dia-s/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) En la gestión 2020 a partir del 1 de febrero al 12 de marzo se entrego desayuno escolar, posteriormente se declaro la pandemia COVID-19, en el mes de noviembre se realizó la entrega de la Canasta Estudiantil
- (2) En la gestión 2021 no se entregaron raciones de desayuno escolar, se entregó la Canasta Escolar. Asimismo, se aclara que hasta el 31 de diciembre de 2021, la Dirección de Educación dependía de la Secretaría Municipal de Educación y Cultura Ciudadana

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c82-cantidad-promedio-de-raciones-de-desayuno-escolar-distribuidas-al-dia-s/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=82&o=c`, API `GET cuadro/82`).
