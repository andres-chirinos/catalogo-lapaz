---
type: Dataset
title: VENDEDORES DE MERCADOS REGISTRADOS POR SEXO, SEGUN MACRODISTRITO Y DISTRITO, 2010-20224(p)
description: En 2024, se registraron 5.868 vendedores de mercados, de los cuales 5.263 son mujeres u 605
  son hombres.
resource: /nodes/vendedores-de-mercados-registrados-por-sexo-segun-macrodistrito-y-distrito-20224/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/vendedores-de-mercados-registrados-por-sexo-segun-macrodistrito-y-distrito-20224/datapackage.yaml
  title: Contrato Frictionless Data Package de VENDEDORES DE MERCADOS REGISTRADOS POR SEXO, SEGUN MACRODISTRITO
    Y DISTRITO, 2010-20224(p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=134)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F134.csv
  title: Espejo histórico en Kaggle (datasets/134.csv)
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
    path: /nodes/vendedores-de-mercados-registrados-por-sexo-segun-macrodistrito-y-distrito-20224/datapackage.yaml
    sha256: 149d963e8eaa8a7155862830d86ee25d434873dcd2987eb6985c004dba17b4ba
  distributions:
  - path: /nodes/vendedores-de-mercados-registrados-por-sexo-segun-macrodistrito-y-distrito-20224/data.csv
    sha256: 807e9d15ed3e0fbca479005df8ba6d1bdc560b0ed1f2a36fc70c8ed49d283c82
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/134
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:broader
    path: /concepts/demografia-pobreza.md
  - predicate: skos:broader
    path: /concepts/macrodistrito.md
  - predicate: dct:conformsTo
    path: /classifications/macrodistritos.md
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# VENDEDORES DE MERCADOS REGISTRADOS POR SEXO, SEGUN MACRODISTRITO Y DISTRITO, 2010-20224(p)

En 2024, se registraron 5.868 vendedores de mercados, de los cuales 5.263 son mujeres u 605 son hombres.[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Demografía, Población y Economía
- **Entidad custodia / fuente:** Secretaría Municipal de Desarrollo Económico - Dirección de Actividades Económicas y Mercados
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=134` (última actualización SIT: `2025-07-23T18:22:48.800Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=375` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/vendedores-de-mercados-registrados-por-sexo-segun-macrodistrito-y-distrito-20224/datapackage.yaml) y [`data.csv`](../nodes/vendedores-de-mercados-registrados-por-sexo-segun-macrodistrito-y-distrito-20224/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/vendedores-de-mercados-registrados-por-sexo-segun-macrodistrito-y-distrito-20224/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=134`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/134.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
