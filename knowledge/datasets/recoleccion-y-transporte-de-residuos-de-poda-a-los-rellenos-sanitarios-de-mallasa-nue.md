---
type: Dataset
title: RECOLECCIÓN Y TRANSPORTE DE RESIDUOS DE PODA, A LOS RELLENOS SANITARIOS DE MALLASA, NUEVO JARDIN
  ALPACOMA Y SAK´A CHURU, 2011-2024 (p)
description: En 2024 se recolectaron y transportaron 3.673 toneladas de residuos de poda
resource: /nodes/recoleccion-y-transporte-de-residuos-de-poda-a-los-rellenos-sanitarios-de-mallasa-nue/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/recoleccion-y-transporte-de-residuos-de-poda-a-los-rellenos-sanitarios-de-mallasa-nue/datapackage.yaml
  title: Contrato Frictionless Data Package de RECOLECCIÓN Y TRANSPORTE DE RESIDUOS DE PODA, A LOS RELLENOS
    SANITARIOS DE MALLASA, NUEVO JARDIN ALPACOMA Y SAK´A CHURU, 2011-2024 (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=171)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F171.csv
  title: Espejo histórico en Kaggle (datasets/171.csv)
- id: directrices-gamlp
  resource: /rules/directrices-estadisticas-gamlp.md
  title: Directrices Estadísticas y Convenciones Metodológicas del GAMLP
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:15:43Z'
x-odkn:
  coverage:
    temporal:
      start: '2011-01-01'
      end: '2024-12-31'
      accrual_periodicity: P1Y
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/recoleccion-y-transporte-de-residuos-de-poda-a-los-rellenos-sanitarios-de-mallasa-nue/datapackage.yaml
    sha256: 67c0d02885050bbce32511ccc89fc53aa97e0d9c244973b55a3407c7897a2355
  distributions:
  - path: /nodes/recoleccion-y-transporte-de-residuos-de-poda-a-los-rellenos-sanitarios-de-mallasa-nue/data.csv
    sha256: 5f6d20aa40662064cc55c222c7442a6d4a0c70ca76666c24c27eeb8d0f3dd18b
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/171
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# RECOLECCIÓN Y TRANSPORTE DE RESIDUOS DE PODA, A LOS RELLENOS SANITARIOS DE MALLASA, NUEVO JARDIN ALPACOMA Y SAK´A CHURU, 2011-2024 (p)

En 2024 se recolectaron y transportaron 3.673 toneladas de residuos de poda[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Residuos Sólidos y Servicios Municipales
- **Entidad custodia / fuente:** Sistema de Regulación y Supervisión Municipal
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=171` (última actualización SIT: `2025-07-23T20:03:38.284Z`).[^sit-datos-abiertos]
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/recoleccion-y-transporte-de-residuos-de-poda-a-los-rellenos-sanitarios-de-mallasa-nue/datapackage.yaml) y [`data.csv`](../nodes/recoleccion-y-transporte-de-residuos-de-poda-a-los-rellenos-sanitarios-de-mallasa-nue/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/recoleccion-y-transporte-de-residuos-de-poda-a-los-rellenos-sanitarios-de-mallasa-nue/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=171`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/171.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
