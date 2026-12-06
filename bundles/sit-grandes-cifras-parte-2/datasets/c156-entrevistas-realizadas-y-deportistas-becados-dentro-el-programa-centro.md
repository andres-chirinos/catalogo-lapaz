---
type: Dataset
title: ENTREVISTAS REALIZADAS Y DEPORTISTAS BECADOS DENTRO EL PROGRAMA CENTRO DE ALTO RENDIMIENTO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NÚMERO DE ENTREVISTAS REALIZADAS Y DEPORTISTAS BECADOS
  DENTRO EL PROGRAMA CENTRO DE ALTO RENDIMIENTO, 2017 - 2021 (p) ((En número de entrevistas y becados)).
  Fuente: Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes.'
resource: /nodes/c156-entrevistas-realizadas-y-deportistas-becados-dentro-el-programa-centro/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c156-entrevistas-realizadas-y-deportistas-becados-dentro-el-programa-centro/datapackage.yaml
  title: Contrato Frictionless Data Package de ENTREVISTAS REALIZADAS Y DEPORTISTAS BECADOS DENTRO EL
    PROGRAMA CENTRO DE ALTO RENDIMIENTO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=156&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=156
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c156-entrevistas-realizadas-y-deportistas-becados-dentro-el-programa-centro/datapackage.yaml
    sha256: ff7bd702677806ef32b179d9519c416b8cf7b5d9c9294bc274d2646c6e4756c7
  distributions:
  - path: /nodes/c156-entrevistas-realizadas-y-deportistas-becados-dentro-el-programa-centro/data.csv
    sha256: cfd38f353058991ef4f820222398227cb9aa139141908bf09649da2116a81ea0
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2017-01-01'
      end: '2025-12-31'
---

# ENTREVISTAS REALIZADAS Y DEPORTISTAS BECADOS DENTRO EL PROGRAMA CENTRO DE ALTO RENDIMIENTO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NÚMERO DE ENTREVISTAS REALIZADAS Y DEPORTISTAS BECADOS DENTRO EL PROGRAMA CENTRO DE ALTO RENDIMIENTO, 2017 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `156` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes
- **Unidad de medida:** (En número de entrevistas y becados)
- **Última actualización SIT:** `2026-05-21T16:50:17.112Z`
- **Registros extraídos:** 54 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c156-entrevistas-realizadas-y-deportistas-becados-dentro-el-programa-centro/datapackage.yaml) y [`data.csv`](../nodes/c156-entrevistas-realizadas-y-deportistas-becados-dentro-el-programa-centro/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: El proyecto se implementó en la gestión 2017 según el Plan de Gobierno 24/7
- Nota 2: En la gestión 2022 no se realizó la apertura del Centro de Alto Rendimiento

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c156-entrevistas-realizadas-y-deportistas-becados-dentro-el-programa-centro/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=156&o=c`, API `GET cuadro/156`).
