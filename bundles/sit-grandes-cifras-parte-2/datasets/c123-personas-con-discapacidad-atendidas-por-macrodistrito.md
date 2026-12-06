---
type: Dataset
title: PERSONAS CON DISCAPACIDAD ATENDIDAS POR MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PERSONAS CON DISCAPACIDAD ATENDIDAS POR MACRODISTRITO,
  2021 (p) ((En número de personas)). Fuente: Secretaria Municipal de Desarrollo Humano -Dirección de
  Atención Social Integral -Unidad de Personas con Discapacidad.'
resource: /nodes/c123-personas-con-discapacidad-atendidas-por-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c123-personas-con-discapacidad-atendidas-por-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de PERSONAS CON DISCAPACIDAD ATENDIDAS POR MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=123&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=123
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c123-personas-con-discapacidad-atendidas-por-macrodistrito/datapackage.yaml
    sha256: bd332c88e49f83f4be036530be259398d21d990a833954212f9547c90dbee8f7
  distributions:
  - path: /nodes/c123-personas-con-discapacidad-atendidas-por-macrodistrito/data.csv
    sha256: 27c6474bc92cbcb2ab29f0524c6c57b098959722dc6f9243e4af5ffc514e169c
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2021-01-01'
      end: '2021-12-31'
---

# PERSONAS CON DISCAPACIDAD ATENDIDAS POR MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PERSONAS CON DISCAPACIDAD ATENDIDAS POR MACRODISTRITO, 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `123` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral -Unidad de Personas con Discapacidad
- **Unidad de medida:** (En número de personas)
- **Última actualización SIT:** `2026-11-13T13:48:46.824Z`
- **Registros extraídos:** 50 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c123-personas-con-discapacidad-atendidas-por-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c123-personas-con-discapacidad-atendidas-por-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Otros se refiere a todas las atenciones de equipo de calificación que no ha registrado información del macrodistrito
- Nota 2: En la gestión 2021 se implemento el proyecto piloto del UPCD en movimiento para brindar atención a la población

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c123-personas-con-discapacidad-atendidas-por-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=123&o=c`, API `GET cuadro/123`).
