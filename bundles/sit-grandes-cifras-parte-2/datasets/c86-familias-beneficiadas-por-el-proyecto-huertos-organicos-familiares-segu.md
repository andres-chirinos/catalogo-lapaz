---
type: Dataset
title: FAMILIAS BENEFICIADAS POR EL PROYECTO "HUERTOS ORGÁNICOS FAMILIARES" SEGÚN TIPO DE PRODUCCIÓN Y
  COMUNIDAD
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: FAMILIAS BENEFICIADAS POR EL PROYECTO "HUERTOS ORGÁNICOS
  FAMILIARES" SEGÚN TIPO DE PRODUCCIÓN Y COMUNIDAD, 2010 - 2021 (p) ((En número)). Fuente: Secretaría
  Municipal de Desarrollo Humano - Dirección de Educación.'
resource: /nodes/c86-familias-beneficiadas-por-el-proyecto-huertos-organicos-familiares-segu/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c86-familias-beneficiadas-por-el-proyecto-huertos-organicos-familiares-segu/datapackage.yaml
  title: Contrato Frictionless Data Package de FAMILIAS BENEFICIADAS POR EL PROYECTO "HUERTOS ORGÁNICOS
    FAMILIARES" SEGÚN TIPO DE PRODUCCIÓN Y COMUNIDAD
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=86&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=86
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c86-familias-beneficiadas-por-el-proyecto-huertos-organicos-familiares-segu/datapackage.yaml
    sha256: 202a9e17a47491bca55b82cfbcaefd642ee72dc16fd49fc17c9fdcde78852d2d
  distributions:
  - path: /nodes/c86-familias-beneficiadas-por-el-proyecto-huertos-organicos-familiares-segu/data.csv
    sha256: bbb40bb769cc60d89aef20c371694d096d9c9be5e7012e325bac36f5990d7522
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# FAMILIAS BENEFICIADAS POR EL PROYECTO "HUERTOS ORGÁNICOS FAMILIARES" SEGÚN TIPO DE PRODUCCIÓN Y COMUNIDAD

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: FAMILIAS BENEFICIADAS POR EL PROYECTO "HUERTOS ORGÁNICOS FAMILIARES" SEGÚN TIPO DE PRODUCCIÓN Y COMUNIDAD, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `86` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Educación
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-10-23T22:04:19.124Z`
- **Registros extraídos:** 208 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c86-familias-beneficiadas-por-el-proyecto-huertos-organicos-familiares-segu/datapackage.yaml) y [`data.csv`](../nodes/c86-familias-beneficiadas-por-el-proyecto-huertos-organicos-familiares-segu/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) En la gestión 2010, se construyeron e implementaron 100 carpas solares con el apoyo técnico y financiero de la FAO y las capacitaciones se llevaron a cabo en las mismas comunidades
- (2) En la gestión 2013 se construyeron 51 huertas familiares en diferentes comunidades de la cuenca de Palcoma teniendo hasta la fecha 151 huertos orgánicos familiares
- (3) En la gestión 2018, se realizó la rehabilitación, reacondicionamiento e implementación de 14 huertos escolares orgánicos que fueron construidos en gestiones anteriores. Se construyeron 11 huertos escolares orgánicos, más la implementación de diferentes tipos de hortalizas. Se implementó 1 huerto escolar a campo abierto
- (4) En las gestiones 2020, 2021 y 2022, no se implementaron huertos orgánicos familiares debido a la pandemia del COVID-19, las unidades educativas se encontraban en actividades académicas en modalidad virtual. Asimismo, se aclara que hasta el 31 de diciembre de 2021, la Dirección de Educación dependía de la Secretaría Municipal de Educación y Cultura Ciudadana
- (5) En las gestiones 2024 y 2025 no se trabajo con huertos familiares, ya que la institución FAO (Organización de las Naciones Unidas para la Alimentación y la Agricultura) terminó gestiones anteriores del proyecto

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c86-familias-beneficiadas-por-el-proyecto-huertos-organicos-familiares-segu/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=86&o=c`, API `GET cuadro/86`).
