---
type: Classification
title: Clasificador de Macrodistritos del Municipio de La Paz
description: Lista controlada de los 9 macrodistritos oficiales del Municipio de La Paz (7 urbanos y 2
  rurales) alineada al GeoJSON oficial del SIT.
resource: /classifications/macrodistritos.csv
tags:
- clasificador
- territorio
- macrodistrito
- lapaz
- TLP:CLEAR
sources:
- id: dp-macrodistritos
  resource: /classifications/macrodistritos.datapackage.yaml
  title: Data Package del Clasificador de Macrodistritos de La Paz
- id: sit-macro-geojson
  resource: https://sitservicios.lapaz.bo/portal-estadistico/assets/data/macro.json
  title: Polígonos oficiales de Macrodistritos (SIT GAMLP)
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:15:43Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /classifications/macrodistritos.datapackage.yaml
    sha256: b16d0741b8ef6c21cb4f2abc45cd23198a48c782828291c310e2bd41fb7593f0
  distributions:
  - path: /classifications/macrodistritos.csv
    sha256: ed5d5147cbc5184f8068c849e3cb0ebd6173ca3fbe37cb4bc56043d12387922f
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:related
    path: /concepts/macrodistrito.md
---

# Clasificador de Macrodistritos del Municipio de La Paz

Lista tabular controlada de los 9 macrodistritos del Municipio de La Paz (7 urbanos y 2 rurales), respaldada por `macrodistritos.csv` y su esquema Frictionless.[^dp-macrodistritos]

La geometría de referencia corresponde al GeoJSON `macrodistritos_alcaldes2015` publicado por el SIT.[^sit-macro-geojson] Para contexto territorial e institucional consultar [Macrodistritos y Desconcentración Territorial](../concepts/macrodistrito.md).

[^dp-macrodistritos]: Data Package y Table Schema de `macrodistritos.csv`.
[^sit-macro-geojson]: Polígonos oficiales de Macrodistritos en `sitservicios.lapaz.bo`.
