---
type: Dataset
title: CÁMARAS DE VIGILANCIA ADMINISTRADAS POR EL GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ SEGÚN CUENCA
description: 'MUNICIPIO DE LA PAZ: CÁMARAS DE VIGILANCIA ADMINISTRADAS POR EL GOBIERNO AUTÓNOMO MUNICIPAL
  DE LA PAZ SEGÚN CUENCA, 2022 (p) ((En número)). Fuente: Secretaría Municipal de Resiliencia y Gestión
  de Vulnerabilidades - Dirección de Análisis del Riesgo y Proyectos Estratégicos - Unidad de Sistema
  de Alerta Temprana.'
resource: /nodes/c603-camaras-de-vigilancia-administradas-por-el-gobierno-autonomo-municipal/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c603-camaras-de-vigilancia-administradas-por-el-gobierno-autonomo-municipal/datapackage.yaml
  title: Contrato Frictionless Data Package de CÁMARAS DE VIGILANCIA ADMINISTRADAS POR EL GOBIERNO AUTÓNOMO
    MUNICIPAL DE LA PAZ SEGÚN CUENCA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=603&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=603
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c603-camaras-de-vigilancia-administradas-por-el-gobierno-autonomo-municipal/datapackage.yaml
    sha256: e929dc75ab5c35ff7b263e009df7b02480c70d480f4cfce6884346b4b223135a
  distributions:
  - path: /nodes/c603-camaras-de-vigilancia-administradas-por-el-gobierno-autonomo-municipal/data.csv
    sha256: 32a6eb6476824042c86e6b4378b839566b1e597f1b69e952d8bf6c49a3242a82
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2022-01-01'
      end: '2025-12-31'
---

# CÁMARAS DE VIGILANCIA ADMINISTRADAS POR EL GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ SEGÚN CUENCA

MUNICIPIO DE LA PAZ: CÁMARAS DE VIGILANCIA ADMINISTRADAS POR EL GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ SEGÚN CUENCA, 2022 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `603` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Resiliencia y Gestión de Vulnerabilidades - Dirección de Análisis del Riesgo y Proyectos Estratégicos - Unidad de Sistema de Alerta Temprana
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-07T15:12:19.346Z`
- **Registros extraídos:** 24 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c603-camaras-de-vigilancia-administradas-por-el-gobierno-autonomo-municipal/datapackage.yaml) y [`data.csv`](../nodes/c603-camaras-de-vigilancia-administradas-por-el-gobierno-autonomo-municipal/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c603-camaras-de-vigilancia-administradas-por-el-gobierno-autonomo-municipal/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=603&o=c`, API `GET cuadro/603`).
