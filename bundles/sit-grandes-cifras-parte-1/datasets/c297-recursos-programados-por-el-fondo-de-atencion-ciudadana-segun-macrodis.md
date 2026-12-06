---
type: Dataset
title: RECURSOS PROGRAMADOS POR EL FONDO DE ATENCIÓN CIUDADANA SEGÚN MACRODISTRITO
description: 'RECURSOS PROGRAMADOS POR EL FONDO DE ATENCIÓN CIUDADANA SEGÚN MACRODISTRITO ((En miles de
  bolivianos)). Fuente: Secretaría Municipal de Planificación - Dirección de Investigación, Información
  y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal.'
resource: /nodes/c297-recursos-programados-por-el-fondo-de-atencion-ciudadana-segun-macrodis/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c297-recursos-programados-por-el-fondo-de-atencion-ciudadana-segun-macrodis/datapackage.yaml
  title: Contrato Frictionless Data Package de RECURSOS PROGRAMADOS POR EL FONDO DE ATENCIÓN CIUDADANA
    SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=297&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=297
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c297-recursos-programados-por-el-fondo-de-atencion-ciudadana-segun-macrodis/datapackage.yaml
    sha256: c7b47074db7870f007b66f4b3fbed0b6c5bbc189ee1083c7086f852337666318
  distributions:
  - path: /nodes/c297-recursos-programados-por-el-fondo-de-atencion-ciudadana-segun-macrodis/data.csv
    sha256: 896924fef730a70bb1eae6bd5b750bb954365b3cbcb64ddd65921809f3cba897
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2024-12-31'
---

# RECURSOS PROGRAMADOS POR EL FONDO DE ATENCIÓN CIUDADANA SEGÚN MACRODISTRITO

RECURSOS PROGRAMADOS POR EL FONDO DE ATENCIÓN CIUDADANA SEGÚN MACRODISTRITO.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `297` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal
- **Unidad de medida:** (En miles de bolivianos)
- **Última actualización SIT:** `2025-07-21T20:26:58.611Z`
- **Registros extraídos:** 450 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c297-recursos-programados-por-el-fondo-de-atencion-ciudadana-segun-macrodis/datapackage.yaml) y [`data.csv`](../nodes/c297-recursos-programados-por-el-fondo-de-atencion-ciudadana-segun-macrodis/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c297-recursos-programados-por-el-fondo-de-atencion-ciudadana-segun-macrodis/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=297&o=c`, API `GET cuadro/297`).
