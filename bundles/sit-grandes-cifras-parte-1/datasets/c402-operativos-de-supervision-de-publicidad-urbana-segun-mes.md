---
type: Dataset
title: OPERATIVOS DE SUPERVISIÓN DE PUBLICIDAD URBANA SEGÚN MES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: OPERATIVOS DE SUPERVISIÓN DE PUBLICIDAD URBANA SEGÚN
  MES, 2010 - 2021 (p) ((En número de operativos)). Fuente: Secretaría Ejecutiva Municipal - Dirección
  de Actividades Económicas, Promoción de Inversiones y Turismo.'
resource: /nodes/c402-operativos-de-supervision-de-publicidad-urbana-segun-mes/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c402-operativos-de-supervision-de-publicidad-urbana-segun-mes/datapackage.yaml
  title: Contrato Frictionless Data Package de OPERATIVOS DE SUPERVISIÓN DE PUBLICIDAD URBANA SEGÚN MES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=402&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=402
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c402-operativos-de-supervision-de-publicidad-urbana-segun-mes/datapackage.yaml
    sha256: 039b3a1c2b4c46b0735cd8060ecc72f3d30e56fff595e846bee0fb690407b469
  distributions:
  - path: /nodes/c402-operativos-de-supervision-de-publicidad-urbana-segun-mes/data.csv
    sha256: d7ef7e3e521b086d25bb10f1da5394f4c14e7090ab5199a1abc890ec931ad48f
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# OPERATIVOS DE SUPERVISIÓN DE PUBLICIDAD URBANA SEGÚN MES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: OPERATIVOS DE SUPERVISIÓN DE PUBLICIDAD URBANA SEGÚN MES, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `402` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Ejecutiva Municipal - Dirección de Actividades Económicas, Promoción de Inversiones y Turismo
- **Unidad de medida:** (En número de operativos)
- **Última actualización SIT:** `2026-11-13T20:41:28.151Z`
- **Registros extraídos:** 192 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c402-operativos-de-supervision-de-publicidad-urbana-segun-mes/datapackage.yaml) y [`data.csv`](../nodes/c402-operativos-de-supervision-de-publicidad-urbana-segun-mes/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Los operativos de supervisión de publicidad se refieren al control realizado de la publicidad emplazada en el ornato público y privado
- (1) Por efectos de la pandemia no se llevó a cabo operativos de supervisión de publicidad urbana
- (2) Se considera aquellos operativos individuales encargados a los funcionarios una vez por mes para verificación de emplazamiento de publicidad en vallas corporativas, realizando 60 operativos en 2024, los restantes 21 fueron operativos tradicionales de concientización o decomiso de elementos publicitarios

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c402-operativos-de-supervision-de-publicidad-urbana-segun-mes/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=402&o=c`, API `GET cuadro/402`).
