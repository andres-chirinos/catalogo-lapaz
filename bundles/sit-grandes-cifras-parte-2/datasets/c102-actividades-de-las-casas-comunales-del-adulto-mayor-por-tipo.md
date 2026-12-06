---
type: Dataset
title: ACTIVIDADES DE LAS CASAS COMUNALES DEL ADULTO MAYOR POR TIPO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ACTIVIDADES DE LAS CASAS COMUNALES DEL ADULTO MAYOR
  POR TIPO, 2013 - 2022 (p) (1) ((En número de personas)). Fuente: Secretaria Municipal de Desarrollo
  Humano -Dirección de Atención Social Integral -Unidad del Adulto Mayor.'
resource: /nodes/c102-actividades-de-las-casas-comunales-del-adulto-mayor-por-tipo/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c102-actividades-de-las-casas-comunales-del-adulto-mayor-por-tipo/datapackage.yaml
  title: Contrato Frictionless Data Package de ACTIVIDADES DE LAS CASAS COMUNALES DEL ADULTO MAYOR POR
    TIPO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=102&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=102
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c102-actividades-de-las-casas-comunales-del-adulto-mayor-por-tipo/datapackage.yaml
    sha256: 17571bfc6e62e0fc243504be3b6ac2ea020a7676f0e29ddf9a34b4dce3ce1daf
  distributions:
  - path: /nodes/c102-actividades-de-las-casas-comunales-del-adulto-mayor-por-tipo/data.csv
    sha256: 04ceee2c75fc18ada18798d3790239bbdf0ecc8387956ea821ad2de4472ea9ef
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2013-01-01'
      end: '2022-12-31'
---

# ACTIVIDADES DE LAS CASAS COMUNALES DEL ADULTO MAYOR POR TIPO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ACTIVIDADES DE LAS CASAS COMUNALES DEL ADULTO MAYOR POR TIPO, 2013 - 2022 (p) (1).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `102` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral -Unidad del Adulto Mayor
- **Unidad de medida:** (En número de personas)
- **Última actualización SIT:** `2026-09-30T14:35:35.596Z`
- **Registros extraídos:** 13 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c102-actividades-de-las-casas-comunales-del-adulto-mayor-por-tipo/datapackage.yaml) y [`data.csv`](../nodes/c102-actividades-de-las-casas-comunales-del-adulto-mayor-por-tipo/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Se corrige datos de las gestiones 2021, 2022, 2023 en base al informe anual de actividades
- (1) Se corrige el nombre para que no haya confusión sobre el proyecto: Casas Comunales del Adulto Mayor
- (2) Se corrige el modelo de información para visibilizar los resultados

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c102-actividades-de-las-casas-comunales-del-adulto-mayor-por-tipo/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=102&o=c`, API `GET cuadro/102`).
