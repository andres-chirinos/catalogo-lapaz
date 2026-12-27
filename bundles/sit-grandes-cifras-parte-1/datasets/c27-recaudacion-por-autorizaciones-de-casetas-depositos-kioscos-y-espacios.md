---
type: Dataset
title: RECAUDACIÓN POR AUTORIZACIONES DE CASETAS, DEPÓSITOS, KIOSCOS Y ESPACIOS EN LA TERMINAL DE BUSES
  LA PAZ SEGÚN MES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RECAUDACIÓN POR AUTORIZACIONES DE CASETAS, DEPÓSITOS,
  KIOSCOS Y ESPACIOS EN LA TERMINAL DE BUSES LA PAZ SEGÚN MES, 2010 - 2021 (p) ((En bolivianos)). Fuente:
  Entidad Descentralizada Municipal Terminal de Buses La Paz.'
resource: /nodes/c27-recaudacion-por-autorizaciones-de-casetas-depositos-kioscos-y-espacios/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c27-recaudacion-por-autorizaciones-de-casetas-depositos-kioscos-y-espacios/datapackage.yaml
  title: Contrato Frictionless Data Package de RECAUDACIÓN POR AUTORIZACIONES DE CASETAS, DEPÓSITOS, KIOSCOS
    Y ESPACIOS EN LA TERMINAL DE BUSES LA PAZ SEGÚN MES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=27&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=27
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c27-recaudacion-por-autorizaciones-de-casetas-depositos-kioscos-y-espacios/datapackage.yaml
    sha256: 4b7b7c746bc9426fe922013f16c708fd4aa8330be538836a1d1aaabf7dec5a63
  distributions:
  - path: /nodes/c27-recaudacion-por-autorizaciones-de-casetas-depositos-kioscos-y-espacios/data.csv
    sha256: 9424614396fa3f891e8834e1531cac21fcdc264b6aa639219c53aadb55ed5305
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# RECAUDACIÓN POR AUTORIZACIONES DE CASETAS, DEPÓSITOS, KIOSCOS Y ESPACIOS EN LA TERMINAL DE BUSES LA PAZ SEGÚN MES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RECAUDACIÓN POR AUTORIZACIONES DE CASETAS, DEPÓSITOS, KIOSCOS Y ESPACIOS EN LA TERMINAL DE BUSES LA PAZ SEGÚN MES, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `27` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Entidad Descentralizada Municipal Terminal de Buses La Paz
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-09-10T13:58:34.765Z`
- **Registros extraídos:** 192 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c27-recaudacion-por-autorizaciones-de-casetas-depositos-kioscos-y-espacios/datapackage.yaml) y [`data.csv`](../nodes/c27-recaudacion-por-autorizaciones-de-casetas-depositos-kioscos-y-espacios/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: A partir del mes de junio de 2015, la Terminal de Buses pasó a depender de la Dirección de Empresas Entidades y Servicios Públicos
- Nota 2: En 2017 la Terminal de Buses paso a ser una Entidad Descentralizada mediante Decreto Municipal 23/2017 de fecha 17 de Agosto de 2017
- Nota 3: En enero del 2019 no se registran recaudaciones porque los cobros se realizan por mes cumplido a febrero
- Nota 4: Para la gestión 2020, no se registra datos debido a las restricciones por la pandemia

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c27-recaudacion-por-autorizaciones-de-casetas-depositos-kioscos-y-espacios/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=27&o=c`, API `GET cuadro/27`).
