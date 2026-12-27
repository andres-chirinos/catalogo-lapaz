---
type: Dataset
title: NUEVOS EQUIPAMIENTOS RECREATIVOS Y ORNAMENTALES CONSTRUIDOS A TRAVÉS DE EMAVERDE SEGÚN TIPOLOGÍA,
  2010-2024 (p)
description: La mayor cantidad de equipamientos recreativos y ornamentales construidos por EMAVERDE se
  realizó en 2010 con 75 equipos y 2011 con 69 equipos. En la gestión 2024, se registraon 17 nuevos equipamientos
  recreativos y ornamentales.
resource: /nodes/nuevos-equipamientos-recreativos-y-ornamentales-construidos-a-traves-de-emaverde-segu/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/nuevos-equipamientos-recreativos-y-ornamentales-construidos-a-traves-de-emaverde-segu/datapackage.yaml
  title: Contrato Frictionless Data Package de NUEVOS EQUIPAMIENTOS RECREATIVOS Y ORNAMENTALES CONSTRUIDOS
    A TRAVÉS DE EMAVERDE SEGÚN TIPOLOGÍA, 2010-2024 (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=164)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F164.csv
  title: Espejo histórico en Kaggle (datasets/164.csv)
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
    path: /nodes/nuevos-equipamientos-recreativos-y-ornamentales-construidos-a-traves-de-emaverde-segu/datapackage.yaml
    sha256: e1ea59556cf78fe1deed4951e8616b37e56cdfe74cb971f94826404f67660b3c
  distributions:
  - path: /nodes/nuevos-equipamientos-recreativos-y-ornamentales-construidos-a-traves-de-emaverde-segu/data.csv
    sha256: ab70f0374bd9f2be9534a1cbe1cd18fa536ac8749cca5995d4f351fb3b1b6e1b
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/164
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# NUEVOS EQUIPAMIENTOS RECREATIVOS Y ORNAMENTALES CONSTRUIDOS A TRAVÉS DE EMAVERDE SEGÚN TIPOLOGÍA, 2010-2024 (p)

La mayor cantidad de equipamientos recreativos y ornamentales construidos por EMAVERDE se realizó en 2010 con 75 equipos y 2011 con 69 equipos. En la gestión 2024, se registraon 17 nuevos equipamientos recreativos y ornamentales.[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Infraestructura, Resiliencia y Vías
- **Entidad custodia / fuente:** Empresa Municipal de Áreas Verdes, Parques y Forestación
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=164` (última actualización SIT: `2025-07-23T19:15:54.077Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=558` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/nuevos-equipamientos-recreativos-y-ornamentales-construidos-a-traves-de-emaverde-segu/datapackage.yaml) y [`data.csv`](../nodes/nuevos-equipamientos-recreativos-y-ornamentales-construidos-a-traves-de-emaverde-segu/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/nuevos-equipamientos-recreativos-y-ornamentales-construidos-a-traves-de-emaverde-segu/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=164`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/164.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
