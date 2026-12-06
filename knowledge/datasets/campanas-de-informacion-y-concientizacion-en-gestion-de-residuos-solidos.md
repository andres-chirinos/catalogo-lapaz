---
type: Dataset
title: CAMPAÑAS DE INFORMACIÓN Y CONCIENTIZACIÓN EN GESTIÓN DE RESIDUOS SÓLIDOS, 2010-2024 (p)
description: En 2024 se realizaron 349 campañas de información, ejecutadas por las empresas concesionarias
  TERSA SA y la Asociación Accidental "La Paz Limpia".
resource: /nodes/campanas-de-informacion-y-concientizacion-en-gestion-de-residuos-solidos/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/campanas-de-informacion-y-concientizacion-en-gestion-de-residuos-solidos/datapackage.yaml
  title: Contrato Frictionless Data Package de CAMPAÑAS DE INFORMACIÓN Y CONCIENTIZACIÓN EN GESTIÓN DE
    RESIDUOS SÓLIDOS, 2010-2024 (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=145)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F145.csv
  title: Espejo histórico en Kaggle (datasets/145.csv)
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
    path: /nodes/campanas-de-informacion-y-concientizacion-en-gestion-de-residuos-solidos/datapackage.yaml
    sha256: 3a4e2828035b30e8afef96571dfa7889c95391d0c3c90a8c4df80072b34630d2
  distributions:
  - path: /nodes/campanas-de-informacion-y-concientizacion-en-gestion-de-residuos-solidos/data.csv
    sha256: 5b363bd6f89e67eda08e4e2dc85a358cb95d487454f2fee958ccee47ae9dcaec
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/145
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# CAMPAÑAS DE INFORMACIÓN Y CONCIENTIZACIÓN EN GESTIÓN DE RESIDUOS SÓLIDOS, 2010-2024 (p)

En 2024 se realizaron 349 campañas de información, ejecutadas por las empresas concesionarias TERSA SA y la Asociación Accidental "La Paz Limpia".[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Residuos Sólidos y Servicios Municipales
- **Entidad custodia / fuente:** Sistema de Regulación y Supervisión Municipal
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=145` (última actualización SIT: `2025-07-23T20:01:00.046Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=504` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/campanas-de-informacion-y-concientizacion-en-gestion-de-residuos-solidos/datapackage.yaml) y [`data.csv`](../nodes/campanas-de-informacion-y-concientizacion-en-gestion-de-residuos-solidos/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/campanas-de-informacion-y-concientizacion-en-gestion-de-residuos-solidos/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=145`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/145.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
