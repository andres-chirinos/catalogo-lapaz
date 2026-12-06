---
type: Dataset
title: ENTREGA DE MATERIAL DEPORTIVO SEGÚN CAMPEONATO DE LA ASOCIACIÓN DE LIGAS DEPORTIVAS ADELPAZ
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ENTREGA DE MATERIAL DEPORTIVO SEGÚN CAMPEONATO DE
  LA ASOCIACIÓN DE LIGAS DEPORTIVAS ADELPAZ, 2010 - 2021 (p) ((En número de premios)). Fuente: Secretaría
  Municipal de Desarrollo Humano - Dirección de Salud y Deportes.'
resource: /nodes/c153-entrega-de-material-deportivo-segun-campeonato-de-la-asociacion-de-lig/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c153-entrega-de-material-deportivo-segun-campeonato-de-la-asociacion-de-lig/datapackage.yaml
  title: Contrato Frictionless Data Package de ENTREGA DE MATERIAL DEPORTIVO SEGÚN CAMPEONATO DE LA ASOCIACIÓN
    DE LIGAS DEPORTIVAS ADELPAZ
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=153&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=153
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c153-entrega-de-material-deportivo-segun-campeonato-de-la-asociacion-de-lig/datapackage.yaml
    sha256: d85538fc10e7d7cfe731485c3f5132b59e9c4a7760c175a3e647a187c3d1b132
  distributions:
  - path: /nodes/c153-entrega-de-material-deportivo-segun-campeonato-de-la-asociacion-de-lig/data.csv
    sha256: 0cff0ae61664a9bd2f0a1a43f0fbe54f549f30d1e28b0c6357dbdb9c0ec19246
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2021-12-31'
---

# ENTREGA DE MATERIAL DEPORTIVO SEGÚN CAMPEONATO DE LA ASOCIACIÓN DE LIGAS DEPORTIVAS ADELPAZ

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ENTREGA DE MATERIAL DEPORTIVO SEGÚN CAMPEONATO DE LA ASOCIACIÓN DE LIGAS DEPORTIVAS ADELPAZ, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `153` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes
- **Unidad de medida:** (En número de premios)
- **Última actualización SIT:** `2026-06-02T20:06:47.976Z`
- **Registros extraídos:** 107 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c153-entrega-de-material-deportivo-segun-campeonato-de-la-asociacion-de-lig/datapackage.yaml) y [`data.csv`](../nodes/c153-entrega-de-material-deportivo-segun-campeonato-de-la-asociacion-de-lig/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota1: En la gestión 2024, en cumplimiento al MOF 2024 se determinó no entregar apoyo de material deportivo a ADELPAZ debido a que no esta contemplado en las atribuciones de la Dirección de Deportes GAMLP
- (1) Campeonatos realizados desde la gestión 2011
- n.r.: no se realizo (por emergencia sanitaria COVID-19, en 2020; 2021)
- nota2: no se realizo entrega de equipamiento, vesitimenta y reconocimiento a falta de coordinacion con las diferentes instituciones

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c153-entrega-de-material-deportivo-segun-campeonato-de-la-asociacion-de-lig/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=153&o=c`, API `GET cuadro/153`).
