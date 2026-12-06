---
type: Dataset
title: INMUEBLES PATRIMONIALES PRESERVADOS SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INMUEBLES PATRIMONIALES PRESERVADOS SEGÚN MACRODISTRITO,
  2010 - 2022 ((En número de inmuebles)). Fuente: Secretaria Municipal de Planificación-Dirección de Desarrollo
  y Adminsitración Territorial-Unidad de Patrimonio Cultural Material.'
resource: /nodes/c424-inmuebles-patrimoniales-preservados-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c424-inmuebles-patrimoniales-preservados-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de INMUEBLES PATRIMONIALES PRESERVADOS SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=424&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=424
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c424-inmuebles-patrimoniales-preservados-segun-macrodistrito/datapackage.yaml
    sha256: 8a988db62bfc4976d0eddc17024dc76e1e1f3432df53363c03ae6ea8f6f4535b
  distributions:
  - path: /nodes/c424-inmuebles-patrimoniales-preservados-segun-macrodistrito/data.csv
    sha256: 3b8cce13a8ea220f89dd0e969b647646e852875daaa32d233059916a6e4d0530
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INMUEBLES PATRIMONIALES PRESERVADOS SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INMUEBLES PATRIMONIALES PRESERVADOS SEGÚN MACRODISTRITO, 2010 - 2022.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `424` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Planificación-Dirección de Desarrollo y Adminsitración Territorial-Unidad de Patrimonio Cultural Material
- **Unidad de medida:** (En número de inmuebles)
- **Última actualización SIT:** `2026-04-15T13:09:54.954Z`
- **Registros extraídos:** 196 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c424-inmuebles-patrimoniales-preservados-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c424-inmuebles-patrimoniales-preservados-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Para la gestión 2013, la actualización esta hecha conforme a lo establecido en el Mapa Nº10 de Administración Patrimonial de la Ley Autonómica Municipal de Uso de Suelo Urbano LUSU Nº 017/2012 - 024/2012 Y 050/2013
- Nota 2: Para la gestión 2014, la actualización esta hecha conforme a lo establecido en el Mapa Nº10 de Administración Patrimonial de la Ley Autonómica Municipal de Uso de Suelo Urbano LUSU Nº 080/2014, misma que continúa vigente hasta la fecha
- Nota 3: Los datos corresponden al número de inmuebles de preservación identificados en la gestión. Están clasificados en tres categorías: Categoría A: (Valor Monumental) El valor monumental corresponde a las áreas, conjuntos, inmuebles y elementos que tienen valor testimonial para la ciudad y que se deben conservar íntegramente por cuanto la alteración de algún elemento significa la perdida irreversible del patrimonio Categoría B: (Valor Patrimonial) El valor patrimonial corresponde a las áreas, conjuntos, inmuebles y elementos que para su preservación admiten intervenciones físicas dirigidas al mejor aprovechamiento del área construida a ser preservada y conservada del patrimonio Categoría C: (Valor de Integración) El valor de integración corresponde a las áreas, conjuntos, inmuebles y elementos que permiten, transformaciones, modificaciones y alteraciones contemporáneas conservando las características propias del entorno
- (1) En la gestión 2017 se incorpora un bien inmueble patrimonial en el Macro IV - San Antonio - Cementerio Judío Categoría C: (Valor de Integración) El valor de integración corresponde a las áreas, conjuntos, inmuebles y elementos que permiten, transformaciones, modificaciones y alteraciones contemporáneas conservando las características propias del entorno
- (2) En la gestión 2020 se han delimitado conjuntos patrimoniales, en cuyos perímetros se encuentran inmuebles patrimoniales, así como en menor número los que no lo son, en atención a ellos se ha cuantificado en una columna los inmuebles patrimoniales y en otra paralela los que no lo son, que sin embargo al encontrarse dentro del conjunto también tienen un grado de preservación en consideración a los patrimoniales de sus entorno inmediato
- (3) En la gestión 2021 se han incluido inmuebles patrimoniales, en cuyos perímetros se encuentran inmuebles patrimoniales identificados
- (4) En la gestión 2022 se desarrolla e implementa el nuevo Sistema de Información del Municipio (SISPAC) para realizar nuevas valoraciones
- (5) En la gestión 2023 se incorpora el Mapa Actualizado 003/2023 aprobado mediante Decreto Municipal, ayudando a la identificación de inmuebles con valor Patrimonial

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c424-inmuebles-patrimoniales-preservados-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=424&o=c`, API `GET cuadro/424`).
