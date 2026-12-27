---
type: Dataset
title: TURISTAS EXTRANJEROS ATENDIDOS SEGÚN CENTRO DE INFORMACIÓN TURÍSTICA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: TURISTAS EXTRANJEROS ATENDIDOS SEGÚN CENTRO DE INFORMACIÓN
  TURÍSTICA, 2010 - 2021 (p) ((En número)). Fuente: Secretaría Ejecutiva Municipal - Dirección de Actividades
  Económicas, Promoción de Inversiones y Turismo.'
resource: /nodes/c44-turistas-extranjeros-atendidos-segun-centro-de-informacion-turistica/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c44-turistas-extranjeros-atendidos-segun-centro-de-informacion-turistica/datapackage.yaml
  title: Contrato Frictionless Data Package de TURISTAS EXTRANJEROS ATENDIDOS SEGÚN CENTRO DE INFORMACIÓN
    TURÍSTICA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=44&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=44
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c44-turistas-extranjeros-atendidos-segun-centro-de-informacion-turistica/datapackage.yaml
    sha256: cbf860ffcbf5961feff79883ca3cee83dda724b613404b625a43148fa26b7cd3
  distributions:
  - path: /nodes/c44-turistas-extranjeros-atendidos-segun-centro-de-informacion-turistica/data.csv
    sha256: 56bce566d6fb128347d2220c0a3926cde40fa4ea18e250f55ce382c4c806f275
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# TURISTAS EXTRANJEROS ATENDIDOS SEGÚN CENTRO DE INFORMACIÓN TURÍSTICA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: TURISTAS EXTRANJEROS ATENDIDOS SEGÚN CENTRO DE INFORMACIÓN TURÍSTICA, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `44` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Ejecutiva Municipal - Dirección de Actividades Económicas, Promoción de Inversiones y Turismo
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-11-10T21:54:30.416Z`
- **Registros extraídos:** 144 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c44-turistas-extranjeros-atendidos-segun-centro-de-informacion-turistica/datapackage.yaml) y [`data.csv`](../nodes/c44-turistas-extranjeros-atendidos-segun-centro-de-informacion-turistica/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota1: La Información de los CIT considera cambios administrativos, aperturas, cierres temporales y modificaciones en el sistema de registro de visitantes
- (1) Se suspendieron las actividades desde marzo debido a la pandemia por COVID-19

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c44-turistas-extranjeros-atendidos-segun-centro-de-informacion-turistica/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=44&o=c`, API `GET cuadro/44`).
