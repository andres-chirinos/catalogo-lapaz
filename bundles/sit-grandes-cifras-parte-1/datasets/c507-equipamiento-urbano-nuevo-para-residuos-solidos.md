---
type: Dataset
title: EQUIPAMIENTO URBANO NUEVO PARA RESIDUOS SÓLIDOS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: EQUIPAMIENTO URBANO NUEVO PARA RESIDUOS SÓLIDOS,
  2010 - 2021 (p) ((En número)). Fuente: Sistema de Regulación y Supervisión Municipal.'
resource: /nodes/c507-equipamiento-urbano-nuevo-para-residuos-solidos/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c507-equipamiento-urbano-nuevo-para-residuos-solidos/datapackage.yaml
  title: Contrato Frictionless Data Package de EQUIPAMIENTO URBANO NUEVO PARA RESIDUOS SÓLIDOS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=507&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=507
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c507-equipamiento-urbano-nuevo-para-residuos-solidos/datapackage.yaml
    sha256: 00f747ec3ae673ff71227dbdc16ac5e22a638df76619955b15f9d6f2253994e0
  distributions:
  - path: /nodes/c507-equipamiento-urbano-nuevo-para-residuos-solidos/data.csv
    sha256: 29b51d9f8abe5dcdbc4562f4469157fc819b7dbb96b3241afb01bd5265f21739
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# EQUIPAMIENTO URBANO NUEVO PARA RESIDUOS SÓLIDOS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: EQUIPAMIENTO URBANO NUEVO PARA RESIDUOS SÓLIDOS, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `507` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Sistema de Regulación y Supervisión Municipal
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-05-21T17:47:33.736Z`
- **Registros extraídos:** 112 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c507-equipamiento-urbano-nuevo-para-residuos-solidos/datapackage.yaml) y [`data.csv`](../nodes/c507-equipamiento-urbano-nuevo-para-residuos-solidos/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Para la gestión 2010 no se instalaron contenedores
- (2) Para la gestión 2012 no se instalaron canastillos. En el caso de los contenedores, se consideran los contenedores distribuidos dentro del programa de Inteligencia Ambiental, abarcando los edificios de administración municipal
- (3) Durante la gestión 2013 no se realizó la instalación de canastillos ni contenedores
- (4) Los datos de la gestión 2015 son los instalados por las empresa SABENPE S.A. y TERSA S.A.
- (5) En la gestión 2015 únicamente la empresa TERSA S.A. instaló contenedores en el área de su Concesión
- (6) Observación: SABENPE cumplió con lo establecido contractualmente hasta la gestión 2015; por lo que el 2016 no instaló nuevo equipamiento urbano
- (7) La Asociación Accidental La Paz Limpia en periodo de implementación instaló un contenedor
- (8) La Asociación Accidental La Paz Limpia implementó la Contenerización de Carga Lateral
- (9) La Asociación Accidental La Paz Limpia implementó la Recolección diferenciada instalando islas verdes y contenedores diferenciados
- (10) Los contenedores de plástico son de 1,1 m3, los contenedores son de 3,2 m3, los canastillos solo están en la ladera Este
- (11) Incorporación de Contenedores metálicos 1,1 m3 a partir de la gestión 2024

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c507-equipamiento-urbano-nuevo-para-residuos-solidos/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=507&o=c`, API `GET cuadro/507`).
