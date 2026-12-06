---
type: Dataset
title: PARTICIPANTES EN ACTIVIDADES Y PROGRAMAS ESPECIALES EN MUSEOS, 2010-2024 (p)
description: En 2024 participaron más de 57 mil personas en diferentes actividades y programas especiales
  de museos.
resource: /nodes/participantes-en-actividades-y-programas-especiales-en-museos/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/participantes-en-actividades-y-programas-especiales-en-museos/datapackage.yaml
  title: Contrato Frictionless Data Package de PARTICIPANTES EN ACTIVIDADES Y PROGRAMAS ESPECIALES EN
    MUSEOS, 2010-2024 (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=170)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F170.csv
  title: Espejo histórico en Kaggle (datasets/170.csv)
- id: directrices-gamlp
  resource: /rules/directrices-estadisticas-gamlp.md
  title: Directrices Estadísticas y Convenciones Metodológicas del GAMLP
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:15:43Z'
x-odkn:
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2024-12-31'
      accrual_periodicity: P1Y
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/participantes-en-actividades-y-programas-especiales-en-museos/datapackage.yaml
    sha256: 2fdb74115a0d8645dc8d1c6fdfc4fa16a811561f0bbec7ebd0516155909e36b0
  distributions:
  - path: /nodes/participantes-en-actividades-y-programas-especiales-en-museos/data.csv
    sha256: 54cb00af19f99684a7af125ac916bf018d5776b7658aaa94fb8eefae757ae43b
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/170
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# PARTICIPANTES EN ACTIVIDADES Y PROGRAMAS ESPECIALES EN MUSEOS, 2010-2024 (p)

En 2024 participaron más de 57 mil personas en diferentes actividades y programas especiales de museos.[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Culturas, Museos y Turismo
- **Entidad custodia / fuente:** Secretaría Municipal de Culturas y Turismo - Dirección de Turismo y Espacios Culturales
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=170` (última actualización SIT: `2025-07-23T15:48:56.933Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=415` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/participantes-en-actividades-y-programas-especiales-en-museos/datapackage.yaml) y [`data.csv`](../nodes/participantes-en-actividades-y-programas-especiales-en-museos/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/participantes-en-actividades-y-programas-especiales-en-museos/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=170`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/170.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
