---
type: Dataset
title: CANTIDAD DE LLAMADAS ATENDIDAS POR LA LÍNEA 156 SEGÚN TIPOLOGÍA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CANTIDAD DE LLAMADAS ATENDIDAS POR LA LÍNEA 156 SEGÚN
  TIPOLOGÍA, 2022 (p) ((En número)). Fuente: Secretaria Municipal de Desarrollo Humano -Dirección de Atención
  Social Integral -Unidad de Defensoría Municipal.'
resource: /nodes/c604-cantidad-de-llamadas-atendidas-por-la-linea-156-segun-tipologia/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c604-cantidad-de-llamadas-atendidas-por-la-linea-156-segun-tipologia/datapackage.yaml
  title: Contrato Frictionless Data Package de CANTIDAD DE LLAMADAS ATENDIDAS POR LA LÍNEA 156 SEGÚN TIPOLOGÍA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=604&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=604
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c604-cantidad-de-llamadas-atendidas-por-la-linea-156-segun-tipologia/datapackage.yaml
    sha256: 8d05a8640655135d509bbd2973fb1665b87edb0c223a357f65b0a3ad622e9448
  distributions:
  - path: /nodes/c604-cantidad-de-llamadas-atendidas-por-la-linea-156-segun-tipologia/data.csv
    sha256: fbb5e211e93d7cbc231e1d34f2b362bbe1505e63702a0b1ca5139c75bebdfcc1
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2022-01-01'
      end: '2025-12-31'
---

# CANTIDAD DE LLAMADAS ATENDIDAS POR LA LÍNEA 156 SEGÚN TIPOLOGÍA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CANTIDAD DE LLAMADAS ATENDIDAS POR LA LÍNEA 156 SEGÚN TIPOLOGÍA, 2022 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `604` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral -Unidad de Defensoría Municipal
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-10T16:07:11.689Z`
- **Registros extraídos:** 92 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c604-cantidad-de-llamadas-atendidas-por-la-linea-156-segun-tipologia/datapackage.yaml) y [`data.csv`](../nodes/c604-cantidad-de-llamadas-atendidas-por-la-linea-156-segun-tipologia/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Para la gestión 2024 no se registraron las llamadas por tipologías
- Nota 3: Durante la gestión 2025 se implementaron nuevas plataformas digitales de atención de telefonía móviles y multimedia, diversificando las vías de entrada de denuncias

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c604-cantidad-de-llamadas-atendidas-por-la-linea-156-segun-tipologia/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=604&o=c`, API `GET cuadro/604`).
