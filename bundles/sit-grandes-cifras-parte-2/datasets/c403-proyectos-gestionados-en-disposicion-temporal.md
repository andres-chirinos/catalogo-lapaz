---
type: Dataset
title: PROYECTOS GESTIONADOS EN DISPOSICIÓN TEMPORAL
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PROYECTOS GESTIONADOS EN DISPOSICIÓN TEMPORAL, 2010
  - 2021 (p) ((En número)). Fuente: Secretaría Ejecutiva Municipal - Dirección de Actividades Económicas,
  Promoción de Inversiones y Turismo.'
resource: /nodes/c403-proyectos-gestionados-en-disposicion-temporal/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c403-proyectos-gestionados-en-disposicion-temporal/datapackage.yaml
  title: Contrato Frictionless Data Package de PROYECTOS GESTIONADOS EN DISPOSICIÓN TEMPORAL
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=403&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=403
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c403-proyectos-gestionados-en-disposicion-temporal/datapackage.yaml
    sha256: 11558a09d57c2416f224dfb89163844318f4a9425e60c18587a12acf4d6783b7
  distributions:
  - path: /nodes/c403-proyectos-gestionados-en-disposicion-temporal/data.csv
    sha256: 1841ad5e7ab3692fae95eba382fe5a0436a84c97ca867cac6e88f54f994df8c5
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PROYECTOS GESTIONADOS EN DISPOSICIÓN TEMPORAL

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PROYECTOS GESTIONADOS EN DISPOSICIÓN TEMPORAL, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `403` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Ejecutiva Municipal - Dirección de Actividades Económicas, Promoción de Inversiones y Turismo
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-07T19:54:36.745Z`
- **Registros extraídos:** 48 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c403-proyectos-gestionados-en-disposicion-temporal/datapackage.yaml) y [`data.csv`](../nodes/c403-proyectos-gestionados-en-disposicion-temporal/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: A partir de la emisión de la Resolución Ejecutiva Nro. 601/2023, del 24 de agosto de 2023, la Unidad de Fomento de Inversiones solamente emite informes económicos para analizar la factibilidad de proyectos de inversión por Uso de Espacios para Publicidad

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c403-proyectos-gestionados-en-disposicion-temporal/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=403&o=c`, API `GET cuadro/403`).
