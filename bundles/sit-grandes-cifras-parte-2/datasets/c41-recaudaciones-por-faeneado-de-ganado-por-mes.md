---
type: Dataset
title: RECAUDACIONES POR FAENEADO DE GANADO POR MES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RECAUDACIONES POR FAENEADO DE GANADO, 2010 - 2021
  (p) ((En bolivianos)). Fuente: Secretaría Ejecutiva Municipal - Centro Municipal de Faeno.'
resource: /nodes/c41-recaudaciones-por-faeneado-de-ganado-por-mes/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c41-recaudaciones-por-faeneado-de-ganado-por-mes/datapackage.yaml
  title: Contrato Frictionless Data Package de RECAUDACIONES POR FAENEADO DE GANADO POR MES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=41&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=41
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c41-recaudaciones-por-faeneado-de-ganado-por-mes/datapackage.yaml
    sha256: e735156f0a33cfcf5ecf54d328b92e0b905e43a93f9e5933e96adc435f6764e5
  distributions:
  - path: /nodes/c41-recaudaciones-por-faeneado-de-ganado-por-mes/data.csv
    sha256: 8ddbaa58f5bd9b6f14e97ae3e87d8414c735b19cc15b8a41b639322d767c3ad8
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2021-12-31'
---

# RECAUDACIONES POR FAENEADO DE GANADO POR MES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RECAUDACIONES POR FAENEADO DE GANADO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `41` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Ejecutiva Municipal - Centro Municipal de Faeno
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-11-13T13:26:19.315Z`
- **Registros extraídos:** 48 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c41-recaudaciones-por-faeneado-de-ganado-por-mes/datapackage.yaml) y [`data.csv`](../nodes/c41-recaudaciones-por-faeneado-de-ganado-por-mes/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: A partir del mes de junio 2015, el Centro Municipal de Faeno pasó a depender de la Dirección de Empresas y Servicios Públicos
- Nota 2: A partir de la gestión 2017 el Centro Municipal de Faeno pasó a depender de la Dirección de Empresas, Entidades y Servicios Públicos
- Nota 3: A partir de la gestión 2022 el Centro Municipal de Faeno pasó a depender de la Dirección de Competitividad e Inversiones de la Secretaría Municipal de Desarrollo Económico
- Nota 4: A partir de la gestión 2023 el Centro Municipal de Faeno pasó a depender de la Secretaría Municipal de Desarrollo Económico
- Nota 5: A partir de la gestión 2025 mediante Decreto Municipal Nº 14/2025 del 18 de junio de 2025, el Centro Municipal de Faeno pasó a depender de la Secretaría Ejecutiva Municipal
- Nota 6: El Centro Municipal de Faeno solo tiene autorización para faenear Bovinos
- (1) El Matadero Municipal en fecha 10 de diciembre de 2010 mediante Resolución Municipal Nº 638, se resuelve el contrato de concesión del matadero con la empresa AGROMEX por incumplimiento e inobservancia reiterada a normas, dictámenes y sanciones por parte del SENASAG y el SIREMU; desde esa fecha el GAMLP se hace cargo nuevamente de la administración con el fin de garantizar la inocuidad y sanidad de la carne
- (2) Se considera los ingresos por la limpieza de menudos, uso de cámara frigorífica
- (3) El Centro Municipal de Faeno solo tiene autorización para faenear Bovinos, y como en fin de año el consumo de carne se incrementa, SENASAG da autorización por unos días para faenear Porcinos

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c41-recaudaciones-por-faeneado-de-ganado-por-mes/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=41&o=c`, API `GET cuadro/41`).
