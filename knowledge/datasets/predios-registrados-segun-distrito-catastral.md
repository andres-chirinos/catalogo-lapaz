---
type: Dataset
title: PREDIOS REGISTRADOS SEGUN DISTRITO CATASTRAL, 2010-2024 (p)
description: Entre 2010 a 2024 se han registrado más de 183 mil predios, siendo 2015 el año con la mayor
  cantidad de estos, alcanzando más de 28 mil predios registrados.
resource: /nodes/predios-registrados-segun-distrito-catastral/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/predios-registrados-segun-distrito-catastral/datapackage.yaml
  title: Contrato Frictionless Data Package de PREDIOS REGISTRADOS SEGUN DISTRITO CATASTRAL, 2010-2024
    (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=127)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F127.csv
  title: Espejo histórico en Kaggle (datasets/127.csv)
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
    path: /nodes/predios-registrados-segun-distrito-catastral/datapackage.yaml
    sha256: 1b4d586954d39d4343d4f5783212b3f09c1f69850ccc96e8d8b8788bd149e72c
  distributions:
  - path: /nodes/predios-registrados-segun-distrito-catastral/data.csv
    sha256: edda79b0cce8c5e2043484a505e5d88bdc2e809714cffd33181b1585d443afd8
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/127
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:broader
    path: /concepts/distrito-catastral.md
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# PREDIOS REGISTRADOS SEGUN DISTRITO CATASTRAL, 2010-2024 (p)

Entre 2010 a 2024 se han registrado más de 183 mil predios, siendo 2015 el año con la mayor cantidad de estos, alcanzando más de 28 mil predios registrados.[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Planificación, Catastro y Territorio
- **Entidad custodia / fuente:** Secretaría Municipal de Planificación - Autoridad Catastral Municipal
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=127` (última actualización SIT: `2025-07-23T13:38:39.672Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=349` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/predios-registrados-segun-distrito-catastral/datapackage.yaml) y [`data.csv`](../nodes/predios-registrados-segun-distrito-catastral/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/predios-registrados-segun-distrito-catastral/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=127`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/127.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
