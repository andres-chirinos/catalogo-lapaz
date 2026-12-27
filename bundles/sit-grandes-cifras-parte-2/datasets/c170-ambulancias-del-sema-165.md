---
type: Dataset
title: AMBULANCIAS DEL SEMA 165
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: AMBULANCIAS DEL SEMA 165, 2010 - 2021 (p) ((En número)).
  Fuente: Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes.'
resource: /nodes/c170-ambulancias-del-sema-165/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c170-ambulancias-del-sema-165/datapackage.yaml
  title: Contrato Frictionless Data Package de AMBULANCIAS DEL SEMA 165
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=170&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=170
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c170-ambulancias-del-sema-165/datapackage.yaml
    sha256: 3b61a14b2e8f0f7ee137fed9d7da2ef58e626bf5cf30a7c11063023349d9727c
  distributions:
  - path: /nodes/c170-ambulancias-del-sema-165/data.csv
    sha256: e63d84ba874d25bf3b1f5e61c419f021e427a9237f8a4350ac631e1d7f1a4c92
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# AMBULANCIAS DEL SEMA 165

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: AMBULANCIAS DEL SEMA 165, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `170` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-05-29T16:44:10.468Z`
- **Registros extraídos:** 16 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c170-ambulancias-del-sema-165/datapackage.yaml) y [`data.csv`](../nodes/c170-ambulancias-del-sema-165/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Con la necesidad de incrementar la capacidad de respuesta de las ambulancias, en instancias superiores se tomó la determinación de transferir una ambulancia a cada uno de los Hospitales Municipales Los Pinos, La Merced, La Portada y Cotahuma en junio de la gestión 2017, quedando las mismas bajo asignación y dependencia de los mencionados Hospitales
- SEMA: Servicio Municipal de Ambulancias

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c170-ambulancias-del-sema-165/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=170&o=c`, API `GET cuadro/170`).
