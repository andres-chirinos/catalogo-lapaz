---
type: Dataset
title: RESIDUOS RECICLABLES RECUPERADOS DE UNIDADES EDUCATIVAS DEL CONSUMO DE ALIMENTO COMPLEMENTARIO
  ESCOLAR PARA RECICLAJE, 2015-2024 (p)
description: En 2024 se recolecto 14.549 kg, de residuos reciclables recuperados de unidades educativas
  del consumo de alimentos complementarios.
resource: /nodes/residuos-reciclables-recuperados-de-unidades-educativas-del-consumo-de-alimento-compl/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/residuos-reciclables-recuperados-de-unidades-educativas-del-consumo-de-alimento-compl/datapackage.yaml
  title: Contrato Frictionless Data Package de RESIDUOS RECICLABLES RECUPERADOS DE UNIDADES EDUCATIVAS
    DEL CONSUMO DE ALIMENTO COMPLEMENTARIO ESCOLAR PARA RECICLAJE, 2015-2024 (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=149)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F149.csv
  title: Espejo histórico en Kaggle (datasets/149.csv)
- id: directrices-gamlp
  resource: /rules/directrices-estadisticas-gamlp.md
  title: Directrices Estadísticas y Convenciones Metodológicas del GAMLP
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:15:43Z'
x-odkn:
  coverage:
    temporal:
      start: '2015-01-01'
      end: '2024-12-31'
      accrual_periodicity: P1Y
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/residuos-reciclables-recuperados-de-unidades-educativas-del-consumo-de-alimento-compl/datapackage.yaml
    sha256: f2c863d2b056e01c74e9091aacb8892af4e399b48985c490496c53b048991e49
  distributions:
  - path: /nodes/residuos-reciclables-recuperados-de-unidades-educativas-del-consumo-de-alimento-compl/data.csv
    sha256: 0fd0e19b6cd00960ac80aa32303a2df25523605b171ada9034a703e443af9d4d
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/149
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:broader
    path: /concepts/macrodistrito.md
  - predicate: dct:conformsTo
    path: /classifications/macrodistritos.md
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# RESIDUOS RECICLABLES RECUPERADOS DE UNIDADES EDUCATIVAS DEL CONSUMO DE ALIMENTO COMPLEMENTARIO ESCOLAR PARA RECICLAJE, 2015-2024 (p)

En 2024 se recolecto 14.549 kg, de residuos reciclables recuperados de unidades educativas del consumo de alimentos complementarios.[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Residuos Sólidos y Servicios Municipales
- **Entidad custodia / fuente:** Secretaría Municipal de Gestión Ambiental
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=149` (última actualización SIT: `2025-07-23T20:06:55.064Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=487` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/residuos-reciclables-recuperados-de-unidades-educativas-del-consumo-de-alimento-compl/datapackage.yaml) y [`data.csv`](../nodes/residuos-reciclables-recuperados-de-unidades-educativas-del-consumo-de-alimento-compl/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/residuos-reciclables-recuperados-de-unidades-educativas-del-consumo-de-alimento-compl/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=149`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/149.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
