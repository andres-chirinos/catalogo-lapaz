---
type: Dataset
title: CONCENTRACIÓN DE MATERIAL PARTICULADO EN SUSPENSIÓN (PM10) DURANTE LAS CAMPAÑAS DE SAN JUAN, 2010-2024
  (p)
description: En la gestión 2024, la mayor cantidad de material particulado se concentra en el Macrodistrito
  Centro.
resource: /nodes/concentracion-de-material-particulado-en-suspension-pm10-durante-las-campanas-de-san/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/concentracion-de-material-particulado-en-suspension-pm10-durante-las-campanas-de-san/datapackage.yaml
  title: Contrato Frictionless Data Package de CONCENTRACIÓN DE MATERIAL PARTICULADO EN SUSPENSIÓN (PM10)
    DURANTE LAS CAMPAÑAS DE SAN JUAN, 2010-2024 (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=157)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F157.csv
  title: Espejo histórico en Kaggle (datasets/157.csv)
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
    path: /nodes/concentracion-de-material-particulado-en-suspension-pm10-durante-las-campanas-de-san/datapackage.yaml
    sha256: 8dc0d2a8762ffe654d2d2a87e2085f2dc473f579351bab360f5d160178fabb85
  distributions:
  - path: /nodes/concentracion-de-material-particulado-en-suspension-pm10-durante-las-campanas-de-san/data.csv
    sha256: 66c0569ed5732b08666dc148d443fdf4ee375597e9f7da96161882b8e1269bd7
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/157
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# CONCENTRACIÓN DE MATERIAL PARTICULADO EN SUSPENSIÓN (PM10) DURANTE LAS CAMPAÑAS DE SAN JUAN, 2010-2024 (p)

En la gestión 2024, la mayor cantidad de material particulado se concentra en el Macrodistrito Centro.[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Medio Ambiente y Calidad del Aire
- **Entidad custodia / fuente:** Secretaría Municipal de Gestión Ambiental - Dirección de Prevención y Control Ambiental
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=157` (última actualización SIT: `2025-07-23T15:09:12.079Z`).[^sit-datos-abiertos]
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/concentracion-de-material-particulado-en-suspension-pm10-durante-las-campanas-de-san/datapackage.yaml) y [`data.csv`](../nodes/concentracion-de-material-particulado-en-suspension-pm10-durante-las-campanas-de-san/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/concentracion-de-material-particulado-en-suspension-pm10-durante-las-campanas-de-san/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=157`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/157.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
