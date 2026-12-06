---
type: Dataset
title: CONDICIÓN DE LAS INFRAESTRUCTURAS POLICIALES SEGÚN MACRODISTRITO, 2010-2024 (p)
description: En 2024 de las 104 Infraestructuras Policiales en el Municipio de La Paz, 94 están en estado
  regular, 9 en estado bueno y 1 en mal estado.
resource: /nodes/condicion-de-las-infraestructuras-policiales-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/condicion-de-las-infraestructuras-policiales-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de CONDICIÓN DE LAS INFRAESTRUCTURAS POLICIALES SEGÚN MACRODISTRITO,
    2010-2024 (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=150)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F150.csv
  title: Espejo histórico en Kaggle (datasets/150.csv)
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
    path: /nodes/condicion-de-las-infraestructuras-policiales-segun-macrodistrito/datapackage.yaml
    sha256: 58b47c9adf245349ec398a36f1a585bf10722ab1ed176ca574e62f5e7e677148
  distributions:
  - path: /nodes/condicion-de-las-infraestructuras-policiales-segun-macrodistrito/data.csv
    sha256: 0eef23e48bceaafa7b7a2f76dea649355fa24a3f17ebfbf31ad4ae6e981ee47d
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/150
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:broader
    path: /concepts/macrodistrito.md
  - predicate: skos:broader
    path: /concepts/seguridad-alumbrado.md
  - predicate: dct:conformsTo
    path: /classifications/macrodistritos.md
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# CONDICIÓN DE LAS INFRAESTRUCTURAS POLICIALES SEGÚN MACRODISTRITO, 2010-2024 (p)

En 2024 de las 104 Infraestructuras Policiales en el Municipio de La Paz, 94 están en estado regular, 9 en estado bueno y 1 en mal estado.[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Seguridad Ciudadana y Alumbrado Público
- **Entidad custodia / fuente:** Secretaría Municipal de Movilidad y Seguridad Ciudadana - Dirección de Seguridad Ciudadana - Unidad de Prevención Situacional
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=150` (última actualización SIT: `2025-07-23T21:02:33.193Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=457` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/condicion-de-las-infraestructuras-policiales-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/condicion-de-las-infraestructuras-policiales-segun-macrodistrito/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/condicion-de-las-infraestructuras-policiales-segun-macrodistrito/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=150`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/150.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
