---
type: Dataset
title: DECLARACIÓN DE EDIFICACIONES PATRIMONIALES CON PROTECCIÓN LEGAL
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: DECLARACIÓN DE EDIFICACIONES PATRIMONIALES CON PROTECCIÓN
  LEGAL, 2010 - 2021 (p) ((En número de inmuebles)). Fuente: Secretaria Municipal de Planificación-Direccion
  de Desarrollo y Administración Territorial-Unidad de Patrimonio Cultural y Material.'
resource: /nodes/c421-declaracion-de-edificaciones-patrimoniales-con-proteccion-legal/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c421-declaracion-de-edificaciones-patrimoniales-con-proteccion-legal/datapackage.yaml
  title: Contrato Frictionless Data Package de DECLARACIÓN DE EDIFICACIONES PATRIMONIALES CON PROTECCIÓN
    LEGAL
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=421&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=421
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c421-declaracion-de-edificaciones-patrimoniales-con-proteccion-legal/datapackage.yaml
    sha256: 69f435b3253311b9b20274705d83f8fa983c2a90adccd0f24e263bfeba81ce3c
  distributions:
  - path: /nodes/c421-declaracion-de-edificaciones-patrimoniales-con-proteccion-legal/data.csv
    sha256: 430128044c652f166aace572db2f2fd3dbe5859ccadf4563cbeb15ba377721ca
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# DECLARACIÓN DE EDIFICACIONES PATRIMONIALES CON PROTECCIÓN LEGAL

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: DECLARACIÓN DE EDIFICACIONES PATRIMONIALES CON PROTECCIÓN LEGAL, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `421` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Planificación-Direccion de Desarrollo y Administración Territorial-Unidad de Patrimonio Cultural y Material
- **Unidad de medida:** (En número de inmuebles)
- **Última actualización SIT:** `2026-04-15T13:04:04.512Z`
- **Registros extraídos:** 16 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c421-declaracion-de-edificaciones-patrimoniales-con-proteccion-legal/datapackage.yaml) y [`data.csv`](../nodes/c421-declaracion-de-edificaciones-patrimoniales-con-proteccion-legal/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Se ha declarado el Cementerio General de La Paz como Conjunto Patrimonial (histórico, arquitectónico y urbano)
- (1) En la gestión 2022, no se han registrado Declaraciones de Edificaciones Patrimoniales con Protección Legal.
- (2) En la gestión 2023, no se han registrado Declaraciones de Edificaciones Patrimoniales con Protección Legal.

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c421-declaracion-de-edificaciones-patrimoniales-con-proteccion-legal/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=421&o=c`, API `GET cuadro/421`).
