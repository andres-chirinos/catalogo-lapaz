---
type: Dataset
title: PRIORIZACIÓN DE PROYECTOS VECINALES CON RECURSOS DEL FONDO DE ATENCIÓN CIUDADANA SEGÚN MACRODISTRITO
  Y DISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PRIORIZACIÓN DE PROYECTOS VECINALES CON RECURSOS
  DEL FONDO DE ATENCIÓN CIUDADANA SEGÚN MACRODISTRITO Y DISTRITO , 2010 - 2021 (p) ((En número y en bolivianos)).
  Fuente: Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas
  Municipales - Línea Base Histórica de Inversión Municipal.'
resource: /nodes/c344-priorizacion-de-proyectos-vecinales-con-recursos-del-fondo-de-atencion/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c344-priorizacion-de-proyectos-vecinales-con-recursos-del-fondo-de-atencion/datapackage.yaml
  title: Contrato Frictionless Data Package de PRIORIZACIÓN DE PROYECTOS VECINALES CON RECURSOS DEL FONDO
    DE ATENCIÓN CIUDADANA SEGÚN MACRODISTRITO Y DISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=344&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=344
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c344-priorizacion-de-proyectos-vecinales-con-recursos-del-fondo-de-atencion/datapackage.yaml
    sha256: b8f37e51a29345df034d65d8713600d6e7a4813ef3dd57555b3d547cda1c8bbe
  distributions:
  - path: /nodes/c344-priorizacion-de-proyectos-vecinales-con-recursos-del-fondo-de-atencion/data.csv
    sha256: 0a577e6985164dca69fd261938bdcf1b8176022080882fd6484c896256bcd964
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2024-12-31'
---

# PRIORIZACIÓN DE PROYECTOS VECINALES CON RECURSOS DEL FONDO DE ATENCIÓN CIUDADANA SEGÚN MACRODISTRITO Y DISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PRIORIZACIÓN DE PROYECTOS VECINALES CON RECURSOS DEL FONDO DE ATENCIÓN CIUDADANA SEGÚN MACRODISTRITO Y DISTRITO , 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `344` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal
- **Unidad de medida:** (En número y en bolivianos)
- **Última actualización SIT:** `2025-07-21T20:53:51.031Z`
- **Registros extraídos:** 420 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c344-priorizacion-de-proyectos-vecinales-con-recursos-del-fondo-de-atencion/datapackage.yaml) y [`data.csv`](../nodes/c344-priorizacion-de-proyectos-vecinales-con-recursos-del-fondo-de-atencion/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c344-priorizacion-de-proyectos-vecinales-con-recursos-del-fondo-de-atencion/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=344&o=c`, API `GET cuadro/344`).
