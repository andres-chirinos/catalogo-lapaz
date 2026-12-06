---
type: Dataset
title: HUERTOS ORGÁNICOS ESCOLARES IMPLEMENTADAS POR UNIDAD EDUCATIVA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: HUERTOS ORGÁNICOS ESCOLARES IMPLEMENTADAS POR UNIDAD
  EDUCATIVA, 2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Desarrollo Humano - Dirección
  de Educación.'
resource: /nodes/c85-huertos-organicos-escolares-implementadas-por-unidad-educativa/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c85-huertos-organicos-escolares-implementadas-por-unidad-educativa/datapackage.yaml
  title: Contrato Frictionless Data Package de HUERTOS ORGÁNICOS ESCOLARES IMPLEMENTADAS POR UNIDAD EDUCATIVA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=85&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=85
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c85-huertos-organicos-escolares-implementadas-por-unidad-educativa/datapackage.yaml
    sha256: 29c9636fbd2914a16ef050295623b78b403f738763d0f634343cc32a390a145f
  distributions:
  - path: /nodes/c85-huertos-organicos-escolares-implementadas-por-unidad-educativa/data.csv
    sha256: d8c831398e75662e28fb79e9ab17ad76373fbb3f96bc8feb1d62228ba13d224f
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# HUERTOS ORGÁNICOS ESCOLARES IMPLEMENTADAS POR UNIDAD EDUCATIVA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: HUERTOS ORGÁNICOS ESCOLARES IMPLEMENTADAS POR UNIDAD EDUCATIVA, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `85` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Educación
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-10-23T21:41:33.941Z`
- **Registros extraídos:** 1488 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c85-huertos-organicos-escolares-implementadas-por-unidad-educativa/datapackage.yaml) y [`data.csv`](../nodes/c85-huertos-organicos-escolares-implementadas-por-unidad-educativa/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: El programa 'Huertos Orgánicos' consiste en la construcción e implementación de huertos orgánicos escolares con fines pedagógicos
- (1) Hasta la gestión 2014 se cuentan con 17 huertos orgánicos en funcionamiento y 3 han sido demolidos por construcción de nueva infraestructura
- (2) En la gestión 2018, se realizó la rehabilitación, reacondicionamiento e implementación de 14 huertos escolares orgánicos que fueron construidos en gestiones anteriores. Se construyeron 11 huertos escolares orgánicos, más la implementación de diferentes tipos de hortalizas. Se implementó 1 huerto escolar orgánico a campo abierto
- (3) En la gestión 2020, no se implementaron huertos orgánicos debido a la pandemia COVID-19
- (4) En la gestión 2021, no se implementaron huertos orgánicos escolares debido a la pandemia COVID-19, las unidades educativas se encontraban en actividades académicas en modalidad virtual
- (5) En la gestión 2022 se inició con la activación de algunos huertos orgánicos, sin embargo, diversas Unidades Educativas mantenían mediad de prevención y de bioseguridad ante la pandemia COVID -19
- (6) La Unidad Educativa Bicentenario La Paz, cuenta con dos Invernaderos, uno construido por el GAMLP y otro por el Ministerio de Educación

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c85-huertos-organicos-escolares-implementadas-por-unidad-educativa/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=85&o=c`, API `GET cuadro/85`).
