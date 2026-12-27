---
type: Dataset
title: PERSONAL QUE TRABAJA EN ESTACIONES INTEGRALES Y MÓDULOS POLICIALES SEGÚN MACRODISTRITO Y DISTRITO,
  2010-2023
description: En 2023 habían 1.122 policías en las Estaciones Integrales y Módulos Policiales en el Municipio
  de La Paz, de los cuales 1.060 eran hombres y 122 mujeres.
resource: /nodes/personal-que-trabaja-en-estaciones-integrales-y-modulos-policiales-segun-macrodistrit/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/personal-que-trabaja-en-estaciones-integrales-y-modulos-policiales-segun-macrodistrit/datapackage.yaml
  title: Contrato Frictionless Data Package de PERSONAL QUE TRABAJA EN ESTACIONES INTEGRALES Y MÓDULOS
    POLICIALES SEGÚN MACRODISTRITO Y DISTRITO, 2010-2023
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=151)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F151.csv
  title: Espejo histórico en Kaggle (datasets/151.csv)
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
      end: '2023-12-31'
      accrual_periodicity: P1Y
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/personal-que-trabaja-en-estaciones-integrales-y-modulos-policiales-segun-macrodistrit/datapackage.yaml
    sha256: d4bda6d3be1db5105421baba4c21bd5c39eccc84d6b578f102373056d78a1f98
  distributions:
  - path: /nodes/personal-que-trabaja-en-estaciones-integrales-y-modulos-policiales-segun-macrodistrit/data.csv
    sha256: bacf2c348543f055ebd5e2ab459f734c44ce4d4dd09126595d65a132be03d26d
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/151
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:broader
    path: /concepts/macrodistrito.md
  - predicate: skos:broader
    path: /concepts/seguridad-alumbrado.md
  - predicate: dct:conformsTo
    path: /classifications/macrodistritos.md
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# PERSONAL QUE TRABAJA EN ESTACIONES INTEGRALES Y MÓDULOS POLICIALES SEGÚN MACRODISTRITO Y DISTRITO, 2010-2023

En 2023 habían 1.122 policías en las Estaciones Integrales y Módulos Policiales en el Municipio de La Paz, de los cuales 1.060 eran hombres y 122 mujeres.[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Seguridad Ciudadana y Alumbrado Público
- **Entidad custodia / fuente:** Secretaría Municipal de Movilidad y Seguridad Ciudadana - Dirección de Seguridad Ciudadana - Unidad de Prevención Situacional
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=151` (última actualización SIT: `2025-07-23T20:53:49.759Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=456` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/personal-que-trabaja-en-estaciones-integrales-y-modulos-policiales-segun-macrodistrit/datapackage.yaml) y [`data.csv`](../nodes/personal-que-trabaja-en-estaciones-integrales-y-modulos-policiales-segun-macrodistrit/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/personal-que-trabaja-en-estaciones-integrales-y-modulos-policiales-segun-macrodistrit/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=151`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/151.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
