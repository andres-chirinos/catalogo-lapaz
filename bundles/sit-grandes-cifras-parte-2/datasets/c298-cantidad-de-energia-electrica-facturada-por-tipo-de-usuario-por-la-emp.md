---
type: Dataset
title: CANTIDAD DE ENERGÍA ELÉCTRICA FACTURADA POR TIPO DE USUARIO, POR LA EMPRESA "DELAPAZ"
description: 'DEPARTAMENTO DE LA PAZ: CANTIDAD DE ENERGÍA ELÉCTRICA FACTURADA POR TIPO DE USUARIO, POR
  LA EMPRESA "DELAPAZ", 2010 - 2021 (p) ((En megavatio hora)). Fuente: Distribuidora de Electricidad de
  La Paz S.A..'
resource: /nodes/c298-cantidad-de-energia-electrica-facturada-por-tipo-de-usuario-por-la-emp/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c298-cantidad-de-energia-electrica-facturada-por-tipo-de-usuario-por-la-emp/datapackage.yaml
  title: Contrato Frictionless Data Package de CANTIDAD DE ENERGÍA ELÉCTRICA FACTURADA POR TIPO DE USUARIO,
    POR LA EMPRESA "DELAPAZ"
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=298&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=298
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c298-cantidad-de-energia-electrica-facturada-por-tipo-de-usuario-por-la-emp/datapackage.yaml
    sha256: 00e17cb418faf283d6e9cbb2c86fee190c5a97966dd52c9640e639e6625051c5
  distributions:
  - path: /nodes/c298-cantidad-de-energia-electrica-facturada-por-tipo-de-usuario-por-la-emp/data.csv
    sha256: 2e2427f15379a3f01c22634d3f0ae36e2efdcdd52e9d1f85e69f229a59e22584
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CANTIDAD DE ENERGÍA ELÉCTRICA FACTURADA POR TIPO DE USUARIO, POR LA EMPRESA "DELAPAZ"

DEPARTAMENTO DE LA PAZ: CANTIDAD DE ENERGÍA ELÉCTRICA FACTURADA POR TIPO DE USUARIO, POR LA EMPRESA "DELAPAZ", 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `298` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Distribuidora de Electricidad de La Paz S.A.
- **Unidad de medida:** (En megavatio hora)
- **Última actualización SIT:** `2026-11-12T21:26:41.446Z`
- **Registros extraídos:** 128 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c298-cantidad-de-energia-electrica-facturada-por-tipo-de-usuario-por-la-emp/datapackage.yaml) y [`data.csv`](../nodes/c298-cantidad-de-energia-electrica-facturada-por-tipo-de-usuario-por-la-emp/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: El megavatio hora (MWh) es una unidad de energía expresada en forma de unidades de potencia × tiempo, con lo que se da a entender que la cantidad de energía de la que se habla es capaz de producir y sustentar una cierta potencia durante un determinado tiempo.
- Nota 2: A partir de la gestión 2021, fueron modificadas las categorías por tipo de usuario de acuerdo a la información remitida por DELAPAZ
- Nota 3: A partir de la gestión 2022 se incluye la categoría Minera
- DELAPAZ: Distribuidora de Electricidad La Paz S.A.

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c298-cantidad-de-energia-electrica-facturada-por-tipo-de-usuario-por-la-emp/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=298&o=c`, API `GET cuadro/298`).
