---
type: Dataset
title: EQUIPAMIENTO URBANO NUEVO PARA RESIDUOS SÓLIDOS, 2010-2024 (p)
description: En 2024 se realizaron 93 equipamientos urbanos nuevos para residuos solidos. En esta gestión
  se añadieron contenedores metálicos de 1,1 mtr3.
resource: /nodes/equipamiento-urbano-nuevo-para-residuos-solidos/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/equipamiento-urbano-nuevo-para-residuos-solidos/datapackage.yaml
  title: Contrato Frictionless Data Package de EQUIPAMIENTO URBANO NUEVO PARA RESIDUOS SÓLIDOS, 2010-2024
    (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=147)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F147.csv
  title: Espejo histórico en Kaggle (datasets/147.csv)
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
    path: /nodes/equipamiento-urbano-nuevo-para-residuos-solidos/datapackage.yaml
    sha256: fe6b0376e85ce9c54bf35b4365660fdf61ffb61174abed63e1b0708cbabf76fb
  distributions:
  - path: /nodes/equipamiento-urbano-nuevo-para-residuos-solidos/data.csv
    sha256: 3b8938ddbcce14dd18f519580ab62f99fbe7780a446f9fcb00eb6ed6ead00cca
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/147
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

# EQUIPAMIENTO URBANO NUEVO PARA RESIDUOS SÓLIDOS, 2010-2024 (p)

En 2024 se realizaron 93 equipamientos urbanos nuevos para residuos solidos. En esta gestión se añadieron contenedores metálicos de 1,1 mtr3.[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Residuos Sólidos y Servicios Municipales
- **Entidad custodia / fuente:** Sistema de Regulación y Supervisión Municipal
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=147` (última actualización SIT: `2025-07-23T19:59:07.853Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=507` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/equipamiento-urbano-nuevo-para-residuos-solidos/datapackage.yaml) y [`data.csv`](../nodes/equipamiento-urbano-nuevo-para-residuos-solidos/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/equipamiento-urbano-nuevo-para-residuos-solidos/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=147`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/147.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
