---
type: Dataset
title: PLATAFORMA DE ATENCIÓN INMEDIATA AL ADULTO MAYOR "PAIAM"
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PLATAFORMA DE ATENCIÓN INMEDIATA AL ADULTO MAYOR
  "PAIAM", 2012 - 2021 (p) ((En número de atenciones)). Fuente: Secretaria Municipal de Desarrollo Humano
  -Dirección de Atención Social Integral -Unidad del Adulto Mayor.'
resource: /nodes/c125-plataforma-de-atencion-inmediata-al-adulto-mayor-paiam/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c125-plataforma-de-atencion-inmediata-al-adulto-mayor-paiam/datapackage.yaml
  title: Contrato Frictionless Data Package de PLATAFORMA DE ATENCIÓN INMEDIATA AL ADULTO MAYOR "PAIAM"
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=125&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=125
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c125-plataforma-de-atencion-inmediata-al-adulto-mayor-paiam/datapackage.yaml
    sha256: 84b3fc7993a0f3920188a9cc3232daaa9aa9c294db42f1ab2df406812f65d879
  distributions:
  - path: /nodes/c125-plataforma-de-atencion-inmediata-al-adulto-mayor-paiam/data.csv
    sha256: 8922c129ad7116e6b5af6a1a7082a1beb8f84f32d7b3b17bced35d1a79601c4f
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2012-01-01'
      end: '2025-12-31'
---

# PLATAFORMA DE ATENCIÓN INMEDIATA AL ADULTO MAYOR "PAIAM"

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PLATAFORMA DE ATENCIÓN INMEDIATA AL ADULTO MAYOR "PAIAM", 2012 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `125` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral -Unidad del Adulto Mayor
- **Unidad de medida:** (En número de atenciones)
- **Última actualización SIT:** `2026-11-13T13:55:32.343Z`
- **Registros extraídos:** 294 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c125-plataforma-de-atencion-inmediata-al-adulto-mayor-paiam/datapackage.yaml) y [`data.csv`](../nodes/c125-plataforma-de-atencion-inmediata-al-adulto-mayor-paiam/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: El proyecto PAIAM brinda orientación y atención psico-socio-legal a personas Adultas-Mayores
- (1) Los datos de 2012 corresponden al periodo de octubre a diciembre
- (2) Los datos de 2015 corresponden al periodo de enero a Junio
- (3) A partir de 2019 la Plataforma de Atención Inmediata al Adulto Mayor (PAIAM) nuevamente dependen de la Dirección de Atención Social Integral (DASI). Los casos de violencia son derivados a la Dirección de Defensoría Municipal (DDM) "violencia en la familia" y al Ministerio de Justicia y Transparencia Institucional (MJTI) "violencia de tercero"
- PAIAM: Plataforma de Atención Inmediata para el Adulto Mayor

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c125-plataforma-de-atencion-inmediata-al-adulto-mayor-paiam/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=125&o=c`, API `GET cuadro/125`).
