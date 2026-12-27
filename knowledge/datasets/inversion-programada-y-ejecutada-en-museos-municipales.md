---
type: Dataset
title: INVERSIÓN PROGRAMADA Y EJECUTADA EN MUSEOS MUNICIPALES, 2010-2024 (p)
description: En 2024, la inversión programada en museos municipales asciende a Bs832.223
resource: /nodes/inversion-programada-y-ejecutada-en-museos-municipales/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/inversion-programada-y-ejecutada-en-museos-municipales/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN PROGRAMADA Y EJECUTADA EN MUSEOS MUNICIPALES,
    2010-2024 (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=158)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F158.csv
  title: Espejo histórico en Kaggle (datasets/158.csv)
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
    path: /nodes/inversion-programada-y-ejecutada-en-museos-municipales/datapackage.yaml
    sha256: 8995b848e5a8cba33914d3e6e17995a7b0dfb4e1d544a2ded68b318d3b7fd5c8
  distributions:
  - path: /nodes/inversion-programada-y-ejecutada-en-museos-municipales/data.csv
    sha256: 6ed5d20dc8a54ddb7f589cb225730b7f9f58e986d69ed280a3284cfb66b26970
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/158
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# INVERSIÓN PROGRAMADA Y EJECUTADA EN MUSEOS MUNICIPALES, 2010-2024 (p)

En 2024, la inversión programada en museos municipales asciende a Bs832.223[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Culturas, Museos y Turismo
- **Entidad custodia / fuente:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=158` (última actualización SIT: `2025-07-23T15:40:20.916Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=320` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/inversion-programada-y-ejecutada-en-museos-municipales/datapackage.yaml) y [`data.csv`](../nodes/inversion-programada-y-ejecutada-en-museos-municipales/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/inversion-programada-y-ejecutada-en-museos-municipales/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=158`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/158.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
