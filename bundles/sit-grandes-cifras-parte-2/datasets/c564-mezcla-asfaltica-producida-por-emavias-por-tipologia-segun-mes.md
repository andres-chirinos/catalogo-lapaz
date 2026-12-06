---
type: Dataset
title: MEZCLA ASFÁLTICA PRODUCIDA POR EMAVIAS POR TIPOLOGÍA SEGÚN MES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: MEZCLA ASFÁLTICA PRODUCIDA POR EMAVÍAS POR TIPOLOGÍA
  SEGÚN MES, 2008 - 2021 (p) ((En metros cúbicos)). Fuente: Empresa Municipal de Asfaltos y Vías.'
resource: /nodes/c564-mezcla-asfaltica-producida-por-emavias-por-tipologia-segun-mes/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c564-mezcla-asfaltica-producida-por-emavias-por-tipologia-segun-mes/datapackage.yaml
  title: Contrato Frictionless Data Package de MEZCLA ASFÁLTICA PRODUCIDA POR EMAVIAS POR TIPOLOGÍA SEGÚN
    MES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=564&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=564
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c564-mezcla-asfaltica-producida-por-emavias-por-tipologia-segun-mes/datapackage.yaml
    sha256: 7db1ea24271633b24757442019c468e7a984ced2277798415c410af9da7756ea
  distributions:
  - path: /nodes/c564-mezcla-asfaltica-producida-por-emavias-por-tipologia-segun-mes/data.csv
    sha256: b2c088fb04b771286869625ce151af254b988b930a94a86196eae2e6c4adac1f
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2008-01-01'
      end: '2025-12-31'
---

# MEZCLA ASFÁLTICA PRODUCIDA POR EMAVIAS POR TIPOLOGÍA SEGÚN MES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: MEZCLA ASFÁLTICA PRODUCIDA POR EMAVÍAS POR TIPOLOGÍA SEGÚN MES, 2008 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `564` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Empresa Municipal de Asfaltos y Vías
- **Unidad de medida:** (En metros cúbicos)
- **Última actualización SIT:** `2026-09-03T19:13:48.316Z`
- **Registros extraídos:** 648 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c564-mezcla-asfaltica-producida-por-emavias-por-tipologia-segun-mes/datapackage.yaml) y [`data.csv`](../nodes/c564-mezcla-asfaltica-producida-por-emavias-por-tipologia-segun-mes/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: La presente certificación corresponde a la información detallada en la gestión 2025, en el entendido que la información anterior a la mencionada gestión, fue validada con certificaciones, informes y con las autoridades correspondientes, en su momento dado
- EMAVÍAS: Empresa Municipal de Asfaltos y Vías

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c564-mezcla-asfaltica-producida-por-emavias-por-tipologia-segun-mes/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=564&o=c`, API `GET cuadro/564`).
