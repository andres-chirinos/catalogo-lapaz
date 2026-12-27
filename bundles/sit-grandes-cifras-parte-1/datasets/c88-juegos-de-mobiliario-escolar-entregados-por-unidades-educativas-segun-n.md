---
type: Dataset
title: JUEGOS DE MOBILIARIO ESCOLAR ENTREGADOS POR UNIDADES EDUCATIVAS SEGÚN NIVEL
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: JUEGOS DE MOBILIARIO ESCOLAR ENTREGADOS POR UNIDADES
  EDUCATIVAS SEGÚN GESTIÓN, 2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Desarrollo
  Humano - Dirección de Educación.'
resource: /nodes/c88-juegos-de-mobiliario-escolar-entregados-por-unidades-educativas-segun-n/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c88-juegos-de-mobiliario-escolar-entregados-por-unidades-educativas-segun-n/datapackage.yaml
  title: Contrato Frictionless Data Package de JUEGOS DE MOBILIARIO ESCOLAR ENTREGADOS POR UNIDADES EDUCATIVAS
    SEGÚN NIVEL
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=88&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=88
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c88-juegos-de-mobiliario-escolar-entregados-por-unidades-educativas-segun-n/datapackage.yaml
    sha256: 19943b3828d61fa5bbacfc820c476b94b3f420cf1c3e4605410ad9e76e686822
  distributions:
  - path: /nodes/c88-juegos-de-mobiliario-escolar-entregados-por-unidades-educativas-segun-n/data.csv
    sha256: 6e295f0a063c7377ab397abd52eb618def2fb94091583be9fd1a4432331856e8
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# JUEGOS DE MOBILIARIO ESCOLAR ENTREGADOS POR UNIDADES EDUCATIVAS SEGÚN NIVEL

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: JUEGOS DE MOBILIARIO ESCOLAR ENTREGADOS POR UNIDADES EDUCATIVAS SEGÚN GESTIÓN, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `88` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Educación
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-10-23T22:23:47.931Z`
- **Registros extraídos:** 128 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c88-juegos-de-mobiliario-escolar-entregados-por-unidades-educativas-segun-n/datapackage.yaml) y [`data.csv`](../nodes/c88-juegos-de-mobiliario-escolar-entregados-por-unidades-educativas-segun-n/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) A partir de la gestión 2016 el mobiliario de primaria se consolida en una sola categoría sin distinción entre inferior y superior
- (2) La gestión 2023 se entregaron 840 pizarras acrílicas

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c88-juegos-de-mobiliario-escolar-entregados-por-unidades-educativas-segun-n/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=88&o=c`, API `GET cuadro/88`).
