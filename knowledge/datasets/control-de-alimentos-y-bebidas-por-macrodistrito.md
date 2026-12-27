---
type: Dataset
title: CONTROL DE ALIMENTOS Y BEBIDAS POR MACRODISTRITO, 2012-2024 (p)
description: En 2024 se han recolectado 144 muestras físico químicas y 291 muestras microbiológicas haciendo
  un total de 435 inspecciones en el Municipio de La Paz.
resource: /nodes/control-de-alimentos-y-bebidas-por-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/control-de-alimentos-y-bebidas-por-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de CONTROL DE ALIMENTOS Y BEBIDAS POR MACRODISTRITO, 2012-2024
    (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=153)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F153.csv
  title: Espejo histórico en Kaggle (datasets/153.csv)
- id: directrices-gamlp
  resource: /rules/directrices-estadisticas-gamlp.md
  title: Directrices Estadísticas y Convenciones Metodológicas del GAMLP
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:15:43Z'
x-odkn:
  coverage:
    temporal:
      start: '2012-01-01'
      end: '2024-12-31'
      accrual_periodicity: P1Y
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/control-de-alimentos-y-bebidas-por-macrodistrito/datapackage.yaml
    sha256: 3f86219fa66549353dc2e2448fc37bd45b7b503d600341d9259d6ffc00ae17f3
  distributions:
  - path: /nodes/control-de-alimentos-y-bebidas-por-macrodistrito/data.csv
    sha256: 09466a8b9d5ff2494f829518e9258698bba37e9393ad22354fde7184bad80ec2
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/153
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:broader
    path: /concepts/macrodistrito.md
  - predicate: dct:conformsTo
    path: /classifications/macrodistritos.md
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# CONTROL DE ALIMENTOS Y BEBIDAS POR MACRODISTRITO, 2012-2024 (p)

En 2024 se han recolectado 144 muestras físico químicas y 291 muestras microbiológicas haciendo un total de 435 inspecciones en el Municipio de La Paz.[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Salud, Nutrición y Deportes
- **Entidad custodia / fuente:** Secretaría Municipal de Salud y Deportes - Laboratorio de Alimentos y Bebidas
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=153` (última actualización SIT: `2025-07-23T20:17:23.956Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=140` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/control-de-alimentos-y-bebidas-por-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/control-de-alimentos-y-bebidas-por-macrodistrito/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/control-de-alimentos-y-bebidas-por-macrodistrito/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=153`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/153.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
