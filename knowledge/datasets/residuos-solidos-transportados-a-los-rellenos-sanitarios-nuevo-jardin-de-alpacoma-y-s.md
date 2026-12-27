---
type: Dataset
title: RESIDUOS SÓLIDOS TRANSPORTADOS A LOS RELLENOS SANITARIOS "NUEVO JARDÍN DE ALPACOMA" y SAK´A CHURU,
  2010-2024 (p)
description: En 2024 se han transportado más de 230 mil toneladas de residuos sólidos a los rellenos sanitarios
  "NUEVO JARDÍN DE ALPACOMA" y SAK´A CHURU.
resource: /nodes/residuos-solidos-transportados-a-los-rellenos-sanitarios-nuevo-jardin-de-alpacoma-y-s/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/residuos-solidos-transportados-a-los-rellenos-sanitarios-nuevo-jardin-de-alpacoma-y-s/datapackage.yaml
  title: Contrato Frictionless Data Package de RESIDUOS SÓLIDOS TRANSPORTADOS A LOS RELLENOS SANITARIOS
    "NUEVO JARDÍN DE ALPACOMA" y SAK´A CHURU, 2010-2024 (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=160)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F160.csv
  title: Espejo histórico en Kaggle (datasets/160.csv)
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
    path: /nodes/residuos-solidos-transportados-a-los-rellenos-sanitarios-nuevo-jardin-de-alpacoma-y-s/datapackage.yaml
    sha256: dd5e3b8bd620f125b6afdb2a7cdb4effad5e080d5b07b103eed32050a44f6e88
  distributions:
  - path: /nodes/residuos-solidos-transportados-a-los-rellenos-sanitarios-nuevo-jardin-de-alpacoma-y-s/data.csv
    sha256: bc898c860e72d71b4701502aa5dd916f60fc52b13e1165b1b81f59f2a916b060
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/160
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:broader
    path: /concepts/residuos-solidos.md
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# RESIDUOS SÓLIDOS TRANSPORTADOS A LOS RELLENOS SANITARIOS "NUEVO JARDÍN DE ALPACOMA" y SAK´A CHURU, 2010-2024 (p)

En 2024 se han transportado más de 230 mil toneladas de residuos sólidos a los rellenos sanitarios "NUEVO JARDÍN DE ALPACOMA" y SAK´A CHURU.[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Planificación, Catastro y Territorio
- **Entidad custodia / fuente:** Sistema de Regulación y Supervisión Municipal
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=160` (última actualización SIT: `2025-07-23T14:52:51.890Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=512` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/residuos-solidos-transportados-a-los-rellenos-sanitarios-nuevo-jardin-de-alpacoma-y-s/datapackage.yaml) y [`data.csv`](../nodes/residuos-solidos-transportados-a-los-rellenos-sanitarios-nuevo-jardin-de-alpacoma-y-s/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/residuos-solidos-transportados-a-los-rellenos-sanitarios-nuevo-jardin-de-alpacoma-y-s/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=160`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/160.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
