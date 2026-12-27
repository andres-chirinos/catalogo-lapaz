---
type: Dataset
title: CONCENTRACIÓN, EN PROMEDIO POR AÑO, DE DIÓXIDO DE NITRÓGENO (NO2) SEGÚN ESTACIÓN DE MONITOREO,
  2010-2024 (p)
description: En 2024, la mayor concentración promedio de dióxido de nitrógeno (NO2) se encuentra en la
  estación de monitoreo Terminal con 61,1 µgNO2/m3, seguido por la estación de monitoreo san Francisco
  (44,7 µgNO2/m3).
resource: /nodes/concentracion-en-promedio-por-ano-de-dioxido-de-nitrogeno-no2-segun-estacion-de-monit/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/concentracion-en-promedio-por-ano-de-dioxido-de-nitrogeno-no2-segun-estacion-de-monit/datapackage.yaml
  title: Contrato Frictionless Data Package de CONCENTRACIÓN, EN PROMEDIO POR AÑO, DE DIÓXIDO DE NITRÓGENO
    (NO2) SEGÚN ESTACIÓN DE MONITOREO, 2010-2024 (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=174)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F174.csv
  title: Espejo histórico en Kaggle (datasets/174.csv)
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
    path: /nodes/concentracion-en-promedio-por-ano-de-dioxido-de-nitrogeno-no2-segun-estacion-de-monit/datapackage.yaml
    sha256: 245a7a111ba210e03de492f635dd5179cf6826b3689987df43935f1d14663046
  distributions:
  - path: /nodes/concentracion-en-promedio-por-ano-de-dioxido-de-nitrogeno-no2-segun-estacion-de-monit/data.csv
    sha256: 06fbb61ffdfa900ce55c84a7f9b2ca337ce1f28ff7d200d5ba5526733c1a25fd
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/174
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:broader
    path: /concepts/calidad-aire.md
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# CONCENTRACIÓN, EN PROMEDIO POR AÑO, DE DIÓXIDO DE NITRÓGENO (NO2) SEGÚN ESTACIÓN DE MONITOREO, 2010-2024 (p)

En 2024, la mayor concentración promedio de dióxido de nitrógeno (NO2) se encuentra en la estación de monitoreo Terminal con 61,1 µgNO2/m3, seguido por la estación de monitoreo san Francisco (44,7 µgNO2/m3).[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Medio Ambiente y Calidad del Aire
- **Entidad custodia / fuente:** Secretaría Municipal de Gestión Ambiental - Dirección de Prevención y Control Ambiental
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=174` (última actualización SIT: `2025-07-23T15:15:13.187Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=492` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/concentracion-en-promedio-por-ano-de-dioxido-de-nitrogeno-no2-segun-estacion-de-monit/datapackage.yaml) y [`data.csv`](../nodes/concentracion-en-promedio-por-ano-de-dioxido-de-nitrogeno-no2-segun-estacion-de-monit/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/concentracion-en-promedio-por-ano-de-dioxido-de-nitrogeno-no2-segun-estacion-de-monit/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=174`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/174.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
