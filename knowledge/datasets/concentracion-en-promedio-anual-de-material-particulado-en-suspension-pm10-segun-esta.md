---
type: Dataset
title: CONCENTRACIÓN, EN PROMEDIO ANUAL, DE MATERIAL PARTICULADO EN SUSPENSIÓN (PM10) SEGÚN ESTACIÓN DE
  MONITOREO, 2010-2024 (p)
description: Acorde a las estaciones de monitoreo, en 2024, la mayor concentración promedio de material
  particulado en suspensión (PM10) se encuentra en Villa Fatima, seguido por Tránsito
resource: /nodes/concentracion-en-promedio-anual-de-material-particulado-en-suspension-pm10-segun-esta/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/concentracion-en-promedio-anual-de-material-particulado-en-suspension-pm10-segun-esta/datapackage.yaml
  title: Contrato Frictionless Data Package de CONCENTRACIÓN, EN PROMEDIO ANUAL, DE MATERIAL PARTICULADO
    EN SUSPENSIÓN (PM10) SEGÚN ESTACIÓN DE MONITOREO, 2010-2024 (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=169)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F169.csv
  title: Espejo histórico en Kaggle (datasets/169.csv)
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
    path: /nodes/concentracion-en-promedio-anual-de-material-particulado-en-suspension-pm10-segun-esta/datapackage.yaml
    sha256: 1d823d3cf77045d09b37dacd3ac8730ea695904e0f8a39dffe014a16d32865d2
  distributions:
  - path: /nodes/concentracion-en-promedio-anual-de-material-particulado-en-suspension-pm10-segun-esta/data.csv
    sha256: 3709d800bdd379e348ecfc5142bce55a5b40349bbeea923d6a02cedb5d4eeba7
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/169
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# CONCENTRACIÓN, EN PROMEDIO ANUAL, DE MATERIAL PARTICULADO EN SUSPENSIÓN (PM10) SEGÚN ESTACIÓN DE MONITOREO, 2010-2024 (p)

Acorde a las estaciones de monitoreo, en 2024, la mayor concentración promedio de material particulado en suspensión (PM10) se encuentra en Villa Fatima, seguido por Tránsito[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Medio Ambiente y Calidad del Aire
- **Entidad custodia / fuente:** Secretaría Municipal de Gestión Ambiental - Dirección de Prevención y Control Ambiental
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=169` (última actualización SIT: `2025-07-23T15:12:48.759Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=493` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/concentracion-en-promedio-anual-de-material-particulado-en-suspension-pm10-segun-esta/datapackage.yaml) y [`data.csv`](../nodes/concentracion-en-promedio-anual-de-material-particulado-en-suspension-pm10-segun-esta/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/concentracion-en-promedio-anual-de-material-particulado-en-suspension-pm10-segun-esta/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=169`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/169.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
