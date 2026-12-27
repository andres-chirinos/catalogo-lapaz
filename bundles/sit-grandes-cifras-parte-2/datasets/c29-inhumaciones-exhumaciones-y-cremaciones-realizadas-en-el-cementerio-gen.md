---
type: Dataset
title: INHUMACIONES, EXHUMACIONES Y CREMACIONES REALIZADAS EN EL CEMENTERIO GENERAL
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INHUMACIONES, EXHUMACIONES Y CREMACIONES REALIZADAS
  EN EL CEMENTERIO GENERAL SEGÚN GESTIÓN, 2010 - 2021 (p) ((En número)). Fuente: Entidad Descentralizada
  Municipal de Cementerios de La Paz.'
resource: /nodes/c29-inhumaciones-exhumaciones-y-cremaciones-realizadas-en-el-cementerio-gen/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c29-inhumaciones-exhumaciones-y-cremaciones-realizadas-en-el-cementerio-gen/datapackage.yaml
  title: Contrato Frictionless Data Package de INHUMACIONES, EXHUMACIONES Y CREMACIONES REALIZADAS EN
    EL CEMENTERIO GENERAL
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=29&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=29
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c29-inhumaciones-exhumaciones-y-cremaciones-realizadas-en-el-cementerio-gen/datapackage.yaml
    sha256: da55398e74e028ecb8555a1508c07cf290bd2f67604e1a3829adf8598154317a
  distributions:
  - path: /nodes/c29-inhumaciones-exhumaciones-y-cremaciones-realizadas-en-el-cementerio-gen/data.csv
    sha256: 6abf20bff0378cf45e3ed10e97865a6902a57dfbec9762d0215789b30731c518
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INHUMACIONES, EXHUMACIONES Y CREMACIONES REALIZADAS EN EL CEMENTERIO GENERAL

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INHUMACIONES, EXHUMACIONES Y CREMACIONES REALIZADAS EN EL CEMENTERIO GENERAL SEGÚN GESTIÓN, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `29` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Entidad Descentralizada Municipal de Cementerios de La Paz
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-11-13T13:09:49.610Z`
- **Registros extraídos:** 64 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c29-inhumaciones-exhumaciones-y-cremaciones-realizadas-en-el-cementerio-gen/datapackage.yaml) y [`data.csv`](../nodes/c29-inhumaciones-exhumaciones-y-cremaciones-realizadas-en-el-cementerio-gen/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Las cremaciones de oficio de cuerpos olvidados de manera independiente se registran a partir de la gestión 2013, la disposición final puede ser en fosas
- (2) Durante la gestión 2025, se realizaron notificaciones previas a los operativos de exhumación mediante avisos en sepulturas y redes sociales. Asimismo, disminuyó la cremación de restos olvidados debido al mantenimiento de los dos hornos crematorios durante el último trimestre.

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c29-inhumaciones-exhumaciones-y-cremaciones-realizadas-en-el-cementerio-gen/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=29&o=c`, API `GET cuadro/29`).
