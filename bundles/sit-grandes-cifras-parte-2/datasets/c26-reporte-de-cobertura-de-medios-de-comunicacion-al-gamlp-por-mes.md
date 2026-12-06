---
type: Dataset
title: REPORTE DE COBERTURA DE MEDIOS DE COMUNICACIÓN AL GAMLP POR MES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: REPORTE DE COBERTURA DE MEDIOS DE COMUNICACIÓN AL
  GAMLP POR AÑO, 2018 - 2020 ((En número)). Fuente: Despacho Alcalde Municipal - Dirección de Comunicación.'
resource: /nodes/c26-reporte-de-cobertura-de-medios-de-comunicacion-al-gamlp-por-mes/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c26-reporte-de-cobertura-de-medios-de-comunicacion-al-gamlp-por-mes/datapackage.yaml
  title: Contrato Frictionless Data Package de REPORTE DE COBERTURA DE MEDIOS DE COMUNICACIÓN AL GAMLP
    POR MES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=26&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=26
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c26-reporte-de-cobertura-de-medios-de-comunicacion-al-gamlp-por-mes/datapackage.yaml
    sha256: 02c28184bb519fe58b0fe0bba11141440e1588b91625566b803e04b0d09d2552
  distributions:
  - path: /nodes/c26-reporte-de-cobertura-de-medios-de-comunicacion-al-gamlp-por-mes/data.csv
    sha256: a054f835f70e5b3c41b9187b42562398893c04012db283ac7653392c6cb4a9b0
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2018-01-01'
      end: '2022-12-31'
---

# REPORTE DE COBERTURA DE MEDIOS DE COMUNICACIÓN AL GAMLP POR MES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: REPORTE DE COBERTURA DE MEDIOS DE COMUNICACIÓN AL GAMLP POR AÑO, 2018 - 2020.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `26` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Despacho Alcalde Municipal - Dirección de Comunicación
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-10-21T21:41:03.465Z`
- **Registros extraídos:** 48 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c26-reporte-de-cobertura-de-medios-de-comunicacion-al-gamlp-por-mes/datapackage.yaml) y [`data.csv`](../nodes/c26-reporte-de-cobertura-de-medios-de-comunicacion-al-gamlp-por-mes/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: En la gestión 2018 se empezó a cuantificar la cobertura de medios televisivos, radiales, prensa y portales web desde el área de Monitoreo de la Dirección de Comunicación Social
- Nota 2: En la gestión 2021 no se realizó la cobertura de medios de comunicación
- Nota 3: A partir de la gestión 2023, se discontinúa la información de cobertura de medios por solicitud de la Unidad de Redes Sociales dependiente de la Dirección de Comunicación

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c26-reporte-de-cobertura-de-medios-de-comunicacion-al-gamlp-por-mes/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=26&o=c`, API `GET cuadro/26`).
