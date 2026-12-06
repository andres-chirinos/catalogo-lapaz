---
type: Dataset
title: SERVICIOS BÁSICOS DISPONIBLES EN LAS ESTACIONES INTEGRALES Y MÓDULOS POLICIALES POR TIPO DE SERVICIO
  SEGÚN MACRODISTRITO, 2010-2024 (p)
description: En 2023 103 módulos policiales contaban con agua y energía eléctrica, 13 con internet, 11
  con teléfono y 5 con gas en el municipio de La Paz.
resource: /nodes/servicios-basicos-disponibles-en-las-estaciones-integrales-y-modulos-policiales-por-t/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/servicios-basicos-disponibles-en-las-estaciones-integrales-y-modulos-policiales-por-t/datapackage.yaml
  title: Contrato Frictionless Data Package de SERVICIOS BÁSICOS DISPONIBLES EN LAS ESTACIONES INTEGRALES
    Y MÓDULOS POLICIALES POR TIPO DE SERVICIO SEGÚN MACRODISTRITO, 2010-2024 (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=129)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F129.csv
  title: Espejo histórico en Kaggle (datasets/129.csv)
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
    path: /nodes/servicios-basicos-disponibles-en-las-estaciones-integrales-y-modulos-policiales-por-t/datapackage.yaml
    sha256: a6cd4a9fa7b4d9c1c256450f1f7913816840da8d5386eec3dcec869a1f787ee2
  distributions:
  - path: /nodes/servicios-basicos-disponibles-en-las-estaciones-integrales-y-modulos-policiales-por-t/data.csv
    sha256: fefd99fa987d3c4ae58505cd295564e50dccee09b5ccc9a0b7751577e91787e6
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/129
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:broader
    path: /concepts/macrodistrito.md
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# SERVICIOS BÁSICOS DISPONIBLES EN LAS ESTACIONES INTEGRALES Y MÓDULOS POLICIALES POR TIPO DE SERVICIO SEGÚN MACRODISTRITO, 2010-2024 (p)

En 2023 103 módulos policiales contaban con agua y energía eléctrica, 13 con internet, 11 con teléfono y 5 con gas en el municipio de La Paz.[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Seguridad Ciudadana y Alumbrado Público
- **Entidad custodia / fuente:** Secretaría Municipal de Movilidad y Seguridad Ciudadana - Dirección de Seguridad Ciudadana - Unidad de Prevención Situacional
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=129` (última actualización SIT: `2025-07-23T20:57:51.555Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=459` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/servicios-basicos-disponibles-en-las-estaciones-integrales-y-modulos-policiales-por-t/datapackage.yaml) y [`data.csv`](../nodes/servicios-basicos-disponibles-en-las-estaciones-integrales-y-modulos-policiales-por-t/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/servicios-basicos-disponibles-en-las-estaciones-integrales-y-modulos-policiales-por-t/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=129`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/129.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
