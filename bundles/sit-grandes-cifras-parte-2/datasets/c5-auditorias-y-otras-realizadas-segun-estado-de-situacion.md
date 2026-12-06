---
type: Dataset
title: AUDITORÍAS Y OTRAS REALIZADAS SEGÚN ESTADO DE SITUACIÓN
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: AUDITORÍAS Y OTRAS REALIZADAS SEGÚN ESTADO DE SITUACIÓN,
  2010 - 2021 (p) ((En número de auditorías internas)). Fuente: Despacho Alcalde Municipal - Unidad de
  Auditoría Interna.'
resource: /nodes/c5-auditorias-y-otras-realizadas-segun-estado-de-situacion/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c5-auditorias-y-otras-realizadas-segun-estado-de-situacion/datapackage.yaml
  title: Contrato Frictionless Data Package de AUDITORÍAS Y OTRAS REALIZADAS SEGÚN ESTADO DE SITUACIÓN
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=5&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=5
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c5-auditorias-y-otras-realizadas-segun-estado-de-situacion/datapackage.yaml
    sha256: 1df1ffc0de277f239a0b5435d91052e96a6c803adffafbf33ca84a3409183077
  distributions:
  - path: /nodes/c5-auditorias-y-otras-realizadas-segun-estado-de-situacion/data.csv
    sha256: 3bead017a15bf805a90b4ca394a4e52a7ef25a7f88c826a7eed8c9148224865a
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# AUDITORÍAS Y OTRAS REALIZADAS SEGÚN ESTADO DE SITUACIÓN

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: AUDITORÍAS Y OTRAS REALIZADAS SEGÚN ESTADO DE SITUACIÓN, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `5` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Despacho Alcalde Municipal - Unidad de Auditoría Interna
- **Unidad de medida:** (En número de auditorías internas)
- **Última actualización SIT:** `2026-10-22T22:36:05.883Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c5-auditorias-y-otras-realizadas-segun-estado-de-situacion/datapackage.yaml) y [`data.csv`](../nodes/c5-auditorias-y-otras-realizadas-segun-estado-de-situacion/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Se compone de auditorías, relevamiento de información, evaluaciones técnicas y seguimientos
- (2) Las auditorías no programadas, corresponden a aquellas que no están planificadas a inicio de gestión y que en muchos casos surgen a requerimiento del Sr. Alcalde, de la Contraloría General del Estado o a iniciativa de la Unidad

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c5-auditorias-y-otras-realizadas-segun-estado-de-situacion/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=5&o=c`, API `GET cuadro/5`).
