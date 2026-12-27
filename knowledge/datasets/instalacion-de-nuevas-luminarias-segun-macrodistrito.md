---
type: Dataset
title: INSTALACIÓN DE NUEVAS LUMINARIAS SEGÚN MACRODISTRITO, 2010-2024 (p)
description: En 2024 se instalaron en el Municipio de La Paz 296 nuevas luminarias, el Macrodistrito Sur
  concentra la mayor cantidad (95) seguido por Periférica (76)
resource: /nodes/instalacion-de-nuevas-luminarias-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/instalacion-de-nuevas-luminarias-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de INSTALACIÓN DE NUEVAS LUMINARIAS SEGÚN MACRODISTRITO, 2010-2024
    (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=179)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F179.csv
  title: Espejo histórico en Kaggle (datasets/179.csv)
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
    path: /nodes/instalacion-de-nuevas-luminarias-segun-macrodistrito/datapackage.yaml
    sha256: 88ed85434ca6c6c6acd8470146b6057b99935db0fcaa5e22c506f8c2563e92a1
  distributions:
  - path: /nodes/instalacion-de-nuevas-luminarias-segun-macrodistrito/data.csv
    sha256: 85d31f58e1fcfaaec31b3c4e096e67925d81db46c4b6e7f0cf73ead60d64cb7d
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/179
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:broader
    path: /concepts/macrodistrito.md
  - predicate: skos:broader
    path: /concepts/seguridad-alumbrado.md
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# INSTALACIÓN DE NUEVAS LUMINARIAS SEGÚN MACRODISTRITO, 2010-2024 (p)

En 2024 se instalaron en el Municipio de La Paz 296 nuevas luminarias, el Macrodistrito Sur concentra la mayor cantidad (95) seguido por Periférica (76)[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Seguridad Ciudadana y Alumbrado Público
- **Entidad custodia / fuente:** Secretaría Municipal de Infraestructura Pública - Dirección de Mantenimiento
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=179` (última actualización SIT: `2025-07-23T20:46:20.989Z`).[^sit-datos-abiertos]
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/instalacion-de-nuevas-luminarias-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/instalacion-de-nuevas-luminarias-segun-macrodistrito/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/instalacion-de-nuevas-luminarias-segun-macrodistrito/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=179`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/179.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
