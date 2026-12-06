---
type: Dataset
title: REPRESENTANTES DE ORGANIZACIONES VECINALES EN LOS TALLERES DEL POA SEGÚN MACRODISTRITO Y DISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: REPRESENTANTES DE ORGANIZACIONES VECINALES EN LOS
  TALLERES DEL POA SEGÚN MACRODISTRITO Y DISTRITO, 2010 - 2021 (p) ((En número)). Fuente: Subalcaldías.'
resource: /nodes/c574-representantes-de-organizaciones-vecinales-en-los-talleres-del-poa-seg/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c574-representantes-de-organizaciones-vecinales-en-los-talleres-del-poa-seg/datapackage.yaml
  title: Contrato Frictionless Data Package de REPRESENTANTES DE ORGANIZACIONES VECINALES EN LOS TALLERES
    DEL POA SEGÚN MACRODISTRITO Y DISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=574&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=574
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c574-representantes-de-organizaciones-vecinales-en-los-talleres-del-poa-seg/datapackage.yaml
    sha256: 344960205d124f9b26f2c583ca426b650e5434d7a86b3d5ffd982023c25f746a
  distributions:
  - path: /nodes/c574-representantes-de-organizaciones-vecinales-en-los-talleres-del-poa-seg/data.csv
    sha256: 784186cbfb9c56fa1756960ab9356af9def3d595fbf2d10183c47441ec2e4f77
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# REPRESENTANTES DE ORGANIZACIONES VECINALES EN LOS TALLERES DEL POA SEGÚN MACRODISTRITO Y DISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: REPRESENTANTES DE ORGANIZACIONES VECINALES EN LOS TALLERES DEL POA SEGÚN MACRODISTRITO Y DISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `574` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Subalcaldías
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-11T21:08:42.479Z`
- **Registros extraídos:** 144 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c574-representantes-de-organizaciones-vecinales-en-los-talleres-del-poa-seg/datapackage.yaml) y [`data.csv`](../nodes/c574-representantes-de-organizaciones-vecinales-en-los-talleres-del-poa-seg/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- POA: Programa Operativo Anual

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c574-representantes-de-organizaciones-vecinales-en-los-talleres-del-poa-seg/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=574&o=c`, API `GET cuadro/574`).
