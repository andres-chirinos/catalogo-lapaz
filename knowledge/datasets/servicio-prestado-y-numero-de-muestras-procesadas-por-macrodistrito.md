---
type: Dataset
title: SERVICIO PRESTADO Y NÚMERO DE MUESTRAS PROCESADAS POR MACRODISTRITO, 2015-2024 (p)
description: En 2024 se han procesado 2.719 muestras procesadas en el municipio de La Paz, siendo el macrodistrito
  Sur el que tiene el mayor número de estas muestras procesadas (1.163 muestras)
resource: /nodes/servicio-prestado-y-numero-de-muestras-procesadas-por-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/servicio-prestado-y-numero-de-muestras-procesadas-por-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de SERVICIO PRESTADO Y NÚMERO DE MUESTRAS PROCESADAS POR MACRODISTRITO,
    2015-2024 (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=178)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F178.csv
  title: Espejo histórico en Kaggle (datasets/178.csv)
- id: directrices-gamlp
  resource: /rules/directrices-estadisticas-gamlp.md
  title: Directrices Estadísticas y Convenciones Metodológicas del GAMLP
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:15:43Z'
x-odkn:
  coverage:
    temporal:
      start: '2015-01-01'
      end: '2024-12-31'
      accrual_periodicity: P1Y
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/servicio-prestado-y-numero-de-muestras-procesadas-por-macrodistrito/datapackage.yaml
    sha256: 5b5ba3c0f7fe0f639dd543f927eedc55c47bc4199e6f1dd8941ab041abb28180
  distributions:
  - path: /nodes/servicio-prestado-y-numero-de-muestras-procesadas-por-macrodistrito/data.csv
    sha256: a68abe17342b6dd46885b85214a2197edd6b985e6e3f78483f009a1c24227820
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/178
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:broader
    path: /concepts/macrodistrito.md
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# SERVICIO PRESTADO Y NÚMERO DE MUESTRAS PROCESADAS POR MACRODISTRITO, 2015-2024 (p)

En 2024 se han procesado 2.719 muestras procesadas en el municipio de La Paz, siendo el macrodistrito Sur el que tiene el mayor número de estas muestras procesadas (1.163 muestras)[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Infraestructura, Resiliencia y Vías
- **Entidad custodia / fuente:** Secretaría Municipal de Resiliencia y Gestión de Vulnerabilidades - Laboratorio de Suelos y Materiales
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=178` (última actualización SIT: `2025-07-23T19:22:16.322Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=208` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/servicio-prestado-y-numero-de-muestras-procesadas-por-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/servicio-prestado-y-numero-de-muestras-procesadas-por-macrodistrito/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/servicio-prestado-y-numero-de-muestras-procesadas-por-macrodistrito/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=178`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/178.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
