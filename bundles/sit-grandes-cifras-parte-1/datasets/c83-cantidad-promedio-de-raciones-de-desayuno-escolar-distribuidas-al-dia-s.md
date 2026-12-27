---
type: Dataset
title: CANTIDAD PROMEDIO DE RACIONES DE DESAYUNO ESCOLAR DISTRIBUIDAS AL DÍA SEGÚN NIVEL
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NÚMERO PROMEDIO DE RACIONES DE DESAYUNO ESCOLAR DISTRIBUIDAS
  AL DÍA SEGÚN NIVEL, 2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Desarrollo Humano
  - Dirección de Educación.'
resource: /nodes/c83-cantidad-promedio-de-raciones-de-desayuno-escolar-distribuidas-al-dia-s/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c83-cantidad-promedio-de-raciones-de-desayuno-escolar-distribuidas-al-dia-s/datapackage.yaml
  title: Contrato Frictionless Data Package de CANTIDAD PROMEDIO DE RACIONES DE DESAYUNO ESCOLAR DISTRIBUIDAS
    AL DÍA SEGÚN NIVEL
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=83&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=83
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c83-cantidad-promedio-de-raciones-de-desayuno-escolar-distribuidas-al-dia-s/datapackage.yaml
    sha256: e9d5caa2ee561f2b8f0e78d9943768dd5ba02b1bc23c3c182e16960f16e5aae7
  distributions:
  - path: /nodes/c83-cantidad-promedio-de-raciones-de-desayuno-escolar-distribuidas-al-dia-s/data.csv
    sha256: 7302f8d4d5852745129cdcafe7d94b7b1b55e78bf9e2512a8048f1a4bed67e94
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CANTIDAD PROMEDIO DE RACIONES DE DESAYUNO ESCOLAR DISTRIBUIDAS AL DÍA SEGÚN NIVEL

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NÚMERO PROMEDIO DE RACIONES DE DESAYUNO ESCOLAR DISTRIBUIDAS AL DÍA SEGÚN NIVEL, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `83` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Educación
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-10-23T21:28:02.333Z`
- **Registros extraídos:** 48 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c83-cantidad-promedio-de-raciones-de-desayuno-escolar-distribuidas-al-dia-s/datapackage.yaml) y [`data.csv`](../nodes/c83-cantidad-promedio-de-raciones-de-desayuno-escolar-distribuidas-al-dia-s/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) A partir del 1 de febrero al 12 de marzo de la gestión 2020 se entregó desayuno escolar, posteriormente se declaró la pandemia COVID-19, en el mes de noviembre se realizó la entrega de la Canasta Estudiantil
- (2) En la gestión 2021 no se entregaron raciones de desayuno escolar, se entregó la Canasta Escolar. Asimismo, se aclara que hasta el 31 de diciembre de 2021, la Dirección de Educación dependía de la Secretaría Municipal de Educación y Cultura Ciudadana

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c83-cantidad-promedio-de-raciones-de-desayuno-escolar-distribuidas-al-dia-s/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=83&o=c`, API `GET cuadro/83`).
