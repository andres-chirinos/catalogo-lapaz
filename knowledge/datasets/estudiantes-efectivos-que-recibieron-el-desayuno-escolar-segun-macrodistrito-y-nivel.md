---
type: Dataset
title: ESTUDIANTES EFECTIVOS QUE RECIBIERON EL DESAYUNO ESCOLAR SEGÚN MACRODISTRITO Y NIVEL, 2010-2024
  (p)
description: En 2024, mas de 129 mil estudiantes recibieron el desayuno escolar; los macrodistritos Periférica
  y Centro tienen mas de 25 mil estudiantes beneficiados con el desayuno escolar
resource: /nodes/estudiantes-efectivos-que-recibieron-el-desayuno-escolar-segun-macrodistrito-y-nivel/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/estudiantes-efectivos-que-recibieron-el-desayuno-escolar-segun-macrodistrito-y-nivel/datapackage.yaml
  title: Contrato Frictionless Data Package de ESTUDIANTES EFECTIVOS QUE RECIBIERON EL DESAYUNO ESCOLAR
    SEGÚN MACRODISTRITO Y NIVEL, 2010-2024 (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=132)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F132.csv
  title: Espejo histórico en Kaggle (datasets/132.csv)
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
    path: /nodes/estudiantes-efectivos-que-recibieron-el-desayuno-escolar-segun-macrodistrito-y-nivel/datapackage.yaml
    sha256: 8ecb754e7df3cbec6cc1ae5e463b2a3e064786f0d07704e7e6f1a1cbfc87108a
  distributions:
  - path: /nodes/estudiantes-efectivos-que-recibieron-el-desayuno-escolar-segun-macrodistrito-y-nivel/data.csv
    sha256: 5a463453cfe1ef00398aaaf2166ff439427c04a6de11ea3b59d81b4bb1834830
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/132
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:broader
    path: /concepts/macrodistrito.md
  - predicate: skos:broader
    path: /concepts/nutricion-educacion.md
  - predicate: dct:conformsTo
    path: /classifications/macrodistritos.md
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# ESTUDIANTES EFECTIVOS QUE RECIBIERON EL DESAYUNO ESCOLAR SEGÚN MACRODISTRITO Y NIVEL, 2010-2024 (p)

En 2024, mas de 129 mil estudiantes recibieron el desayuno escolar; los macrodistritos Periférica y Centro tienen mas de 25 mil estudiantes beneficiados con el desayuno escolar[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Educación y Desarrollo Social
- **Entidad custodia / fuente:**  Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=132` (última actualización SIT: `2025-07-23T18:45:25.719Z`).[^sit-datos-abiertos]
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/estudiantes-efectivos-que-recibieron-el-desayuno-escolar-segun-macrodistrito-y-nivel/datapackage.yaml) y [`data.csv`](../nodes/estudiantes-efectivos-que-recibieron-el-desayuno-escolar-segun-macrodistrito-y-nivel/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/estudiantes-efectivos-que-recibieron-el-desayuno-escolar-segun-macrodistrito-y-nivel/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=132`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/132.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
