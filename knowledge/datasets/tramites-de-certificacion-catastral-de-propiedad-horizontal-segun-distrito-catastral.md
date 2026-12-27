---
type: Dataset
title: TRAMITES DE CERTIFICACION CATASTRAL DE PROPIEDAD HORIZONTAL SEGUN DISTRITO CATASTRAL, 2010-2022
  (p)
description: Entre 2010 a 2024 se ha realizado la certificación de más de 84 mil tramites catastrales,
  siendo 2010 el año con la mayor cantidad de certificaciones alcanzando más de 17 mil tramites catastrales.
resource: /nodes/tramites-de-certificacion-catastral-de-propiedad-horizontal-segun-distrito-catastral/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/tramites-de-certificacion-catastral-de-propiedad-horizontal-segun-distrito-catastral/datapackage.yaml
  title: Contrato Frictionless Data Package de TRAMITES DE CERTIFICACION CATASTRAL DE PROPIEDAD HORIZONTAL
    SEGUN DISTRITO CATASTRAL, 2010-2022 (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=126)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F126.csv
  title: Espejo histórico en Kaggle (datasets/126.csv)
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
      end: '2022-12-31'
      accrual_periodicity: P1Y
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/tramites-de-certificacion-catastral-de-propiedad-horizontal-segun-distrito-catastral/datapackage.yaml
    sha256: c21b075d9bc6aa9f1842b1069f9ba65363d8f06355d7e17df6d21682e83fb0d7
  distributions:
  - path: /nodes/tramites-de-certificacion-catastral-de-propiedad-horizontal-segun-distrito-catastral/data.csv
    sha256: 331ff96e9d78ab5b3443a12f59226b5d45640ea69ff8552929ee1f1b59484779
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/126
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:broader
    path: /concepts/catastro-edificaciones.md
  - predicate: skos:broader
    path: /concepts/distrito-catastral.md
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# TRAMITES DE CERTIFICACION CATASTRAL DE PROPIEDAD HORIZONTAL SEGUN DISTRITO CATASTRAL, 2010-2022 (p)

Entre 2010 a 2024 se ha realizado la certificación de más de 84 mil tramites catastrales, siendo 2010 el año con la mayor cantidad de certificaciones alcanzando más de 17 mil tramites catastrales.[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Planificación, Catastro y Territorio
- **Entidad custodia / fuente:** Secretaría Municipal de Planificación - Dirección de Desarrollo y Administración Territorial
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=126` (última actualización SIT: `2025-07-23T14:58:11.277Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=294` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/tramites-de-certificacion-catastral-de-propiedad-horizontal-segun-distrito-catastral/datapackage.yaml) y [`data.csv`](../nodes/tramites-de-certificacion-catastral-de-propiedad-horizontal-segun-distrito-catastral/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/tramites-de-certificacion-catastral-de-propiedad-horizontal-segun-distrito-catastral/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=126`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/126.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
