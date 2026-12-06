---
type: Dataset
title: CONCENTRACIÓN DE OZONO TROPOSFÉRICO (O3) EN PROMEDIO ANUAL SEGÚN ESTACIÓN DE MONITOREO, 2010-2024
  (p)
description: En 2023 la mayor concentración de ozono troposférico en promedio fue registrado en la estación
  de monitoreo "Plan Autopista" con 34 μgO3/m3, seguido de San Antonio con 32 μgO3/m3.
resource: /nodes/concentracion-de-ozono-troposferico-o3-en-promedio-anual-segun-estacion-de-monitoreo/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/concentracion-de-ozono-troposferico-o3-en-promedio-anual-segun-estacion-de-monitoreo/datapackage.yaml
  title: Contrato Frictionless Data Package de CONCENTRACIÓN DE OZONO TROPOSFÉRICO (O3) EN PROMEDIO ANUAL
    SEGÚN ESTACIÓN DE MONITOREO, 2010-2024 (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=163)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F163.csv
  title: Espejo histórico en Kaggle (datasets/163.csv)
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
    path: /nodes/concentracion-de-ozono-troposferico-o3-en-promedio-anual-segun-estacion-de-monitoreo/datapackage.yaml
    sha256: 7598081be917f89f3fe5d0cf5c0eafe035728a59eef3c1562c8ad5ffef3a5886
  distributions:
  - path: /nodes/concentracion-de-ozono-troposferico-o3-en-promedio-anual-segun-estacion-de-monitoreo/data.csv
    sha256: cdacb0edf815e9c8d7026d35e02e5dd2cdebb94d01bf544a493ac4beefa0f466
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/163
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

# CONCENTRACIÓN DE OZONO TROPOSFÉRICO (O3) EN PROMEDIO ANUAL SEGÚN ESTACIÓN DE MONITOREO, 2010-2024 (p)

En 2023 la mayor concentración de ozono troposférico en promedio fue registrado en la estación de monitoreo "Plan Autopista" con 34 μgO3/m3, seguido de San Antonio con 32 μgO3/m3.[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Medio Ambiente y Calidad del Aire
- **Entidad custodia / fuente:** Secretaría Municipal de Gestión Ambiental - Dirección de Prevención y Control Ambiental
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=163` (última actualización SIT: `2025-07-23T15:11:10.258Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=491` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/concentracion-de-ozono-troposferico-o3-en-promedio-anual-segun-estacion-de-monitoreo/datapackage.yaml) y [`data.csv`](../nodes/concentracion-de-ozono-troposferico-o3-en-promedio-anual-segun-estacion-de-monitoreo/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/concentracion-de-ozono-troposferico-o3-en-promedio-anual-segun-estacion-de-monitoreo/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=163`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/163.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
