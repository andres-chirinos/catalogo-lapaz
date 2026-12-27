---
type: Dataset
title: CANTIDAD DE TALLERES CON DIRIGENTES DISTRITALES Y JUNTAS VECINALES SEGÚN MACRODISTRITO Y DISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NÚMERO DE TALLERES CON DIRIGENTES DISTRITALES Y JUNTAS
  VECINALES SEGÚN MACRODISTRITO Y DISTRITO, 2010 - 2021 (p) ((En número)). Fuente: Subalcaldias.'
resource: /nodes/c578-cantidad-de-talleres-con-dirigentes-distritales-y-juntas-vecinales-seg/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c578-cantidad-de-talleres-con-dirigentes-distritales-y-juntas-vecinales-seg/datapackage.yaml
  title: Contrato Frictionless Data Package de CANTIDAD DE TALLERES CON DIRIGENTES DISTRITALES Y JUNTAS
    VECINALES SEGÚN MACRODISTRITO Y DISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=578&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=578
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c578-cantidad-de-talleres-con-dirigentes-distritales-y-juntas-vecinales-seg/datapackage.yaml
    sha256: e03dece960f5893ebe4a62da3ff2eb7a68997a5570cce81f58a2cb4caa41e18f
  distributions:
  - path: /nodes/c578-cantidad-de-talleres-con-dirigentes-distritales-y-juntas-vecinales-seg/data.csv
    sha256: 5215c2b22efe2cec4a39fd32709f5d2accb85e765e7f198d5bf0ab5eb121e571
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CANTIDAD DE TALLERES CON DIRIGENTES DISTRITALES Y JUNTAS VECINALES SEGÚN MACRODISTRITO Y DISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NÚMERO DE TALLERES CON DIRIGENTES DISTRITALES Y JUNTAS VECINALES SEGÚN MACRODISTRITO Y DISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `578` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Subalcaldias
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-11T21:09:05.899Z`
- **Registros extraídos:** 144 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c578-cantidad-de-talleres-con-dirigentes-distritales-y-juntas-vecinales-seg/datapackage.yaml) y [`data.csv`](../nodes/c578-cantidad-de-talleres-con-dirigentes-distritales-y-juntas-vecinales-seg/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Durante la gestión 2020 no se realizaron talleres con dirigentes distritales y juntas vecinas debido a la pandemia por COVID-19

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c578-cantidad-de-talleres-con-dirigentes-distritales-y-juntas-vecinales-seg/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=578&o=c`, API `GET cuadro/578`).
