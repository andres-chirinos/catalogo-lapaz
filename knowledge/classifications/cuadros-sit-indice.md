---
type: Classification
title: Índice Maestro de Cuadros Estadísticos del SIT La Paz
description: 'Registro tabular completo de los 615 cuadros estadísticos publicados en #/datos-estadisticos
  del Portal Estadístico de La Paz, cruzados con los datasets de #/datos-abiertos.'
resource: /classifications/cuadros-sit-indice.csv
tags:
- indice
- sit
- datos-estadisticos
- lapaz
- TLP:CLEAR
sources:
- id: dp-cuadros-sit
  resource: /classifications/cuadros-sit-indice.datapackage.yaml
  title: Data Package del Índice Maestro de Cuadros SIT
- id: sit-datos-estadisticos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-estadisticos
  title: Portal Estadístico de La Paz - Datos Estadísticos (API cuadro/indice)
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:15:43Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /classifications/cuadros-sit-indice.datapackage.yaml
    sha256: 0ab4d301dadd11d68ef8767b33cbfadd718aac917cfa0234339a16639540365f
  distributions:
  - path: /classifications/cuadros-sit-indice.csv
    sha256: c35ef85f01979a13a0136bf53c34b92d40b468ac490cdbb1f5e08652971433f8
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# Índice Maestro de Cuadros Estadísticos del SIT La Paz

Inventario legible por máquina de los **615 cuadros estadísticos** expuestos por `POST cuadro/indice` en el Portal Estadístico de La Paz (4 capítulos: Aspectos Generales, Información General, Grandes Cifras y Anexos).[^sit-datos-estadisticos]

Cada fila registra `cdr_id`, capítulo, título oficial, enlace directo al visor `#/service?id=<cdr_id>&o=c` y si ya cuenta con correspondencia en `#/datos-abiertos` (`dab_id`).[^dp-cuadros-sit] Este índice se actualiza automáticamente mediante `scripts/sync_sit_lapaz.py index`.

[^dp-cuadros-sit]: Data Package y Table Schema de `cuadros-sit-indice.csv`.
[^sit-datos-estadisticos]: Portal Estadístico del Municipio de La Paz (`#/datos-estadisticos`).
