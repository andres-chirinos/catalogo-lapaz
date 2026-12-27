---
type: Dataset
title: ACTIVIDADES Y POBLACIÓN BENEFICIADA DENTRO EL PROGRAMA DEPORTE RECREATIVO SEGÚN ACTIVIDAD, 2010-2024
  (p)
description: En 2024 se llevó a cabo la actividad "cochecitos de motor" mismos que beneficio a 175 personas
resource: /nodes/actividades-y-poblacion-beneficiada-dentro-el-programa-deporte-recreativo-segun-activ/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/actividades-y-poblacion-beneficiada-dentro-el-programa-deporte-recreativo-segun-activ/datapackage.yaml
  title: Contrato Frictionless Data Package de ACTIVIDADES Y POBLACIÓN BENEFICIADA DENTRO EL PROGRAMA
    DEPORTE RECREATIVO SEGÚN ACTIVIDAD, 2010-2024 (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=173)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F173.csv
  title: Espejo histórico en Kaggle (datasets/173.csv)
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
    path: /nodes/actividades-y-poblacion-beneficiada-dentro-el-programa-deporte-recreativo-segun-activ/datapackage.yaml
    sha256: 98c71c4d369344abe996f16baba1c90440b9175cd5dc01abc85520f179a08be9
  distributions:
  - path: /nodes/actividades-y-poblacion-beneficiada-dentro-el-programa-deporte-recreativo-segun-activ/data.csv
    sha256: aa110b220aef9d3c78ebaabe4647774a5c6189c87f955c45d57b88d6ed0f17a3
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/173
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# ACTIVIDADES Y POBLACIÓN BENEFICIADA DENTRO EL PROGRAMA DEPORTE RECREATIVO SEGÚN ACTIVIDAD, 2010-2024 (p)

En 2024 se llevó a cabo la actividad "cochecitos de motor" mismos que beneficio a 175 personas[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Salud, Nutrición y Deportes
- **Entidad custodia / fuente:** Secretaría Municipal de Salud y Deportes – Dirección de Deportes
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=173` (última actualización SIT: `2025-07-23T20:27:44.218Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=146` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/actividades-y-poblacion-beneficiada-dentro-el-programa-deporte-recreativo-segun-activ/datapackage.yaml) y [`data.csv`](../nodes/actividades-y-poblacion-beneficiada-dentro-el-programa-deporte-recreativo-segun-activ/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/actividades-y-poblacion-beneficiada-dentro-el-programa-deporte-recreativo-segun-activ/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=173`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/173.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
