---
type: Dataset
title: INFRAESTRUCTURAS EDUCATIVAS Y MATRÍCULA ESCOLAR POR MACRODISTRITO, 2024
description: Relevamiento censal de 427 centros y unidades educativas por macrodistrito, turno, tipo de
  infraestructura y matrícula inicial, primaria y secundaria.
resource: /nodes/infraestructuras-educativas-municipales-2024/data.csv
tags:
- lapaz
- gamlp
- educacion
- dataton
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/infraestructuras-educativas-municipales-2024/datapackage.yaml
  title: Contrato Frictionless Data Package de INFRAESTRUCTURAS EDUCATIVAS Y MATRÍCULA ESCOLAR POR MACRODISTRITO,
    2024
- id: dataton-lapaz-2026
  resource: https://datosbolivia.github.io/lapaz/
  title: Datatón La Paz 2026 Punto Cero
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:15:43Z'
x-odkn:
  coverage:
    temporal:
      start: '2024-01-01'
      end: '2024-12-31'
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/infraestructuras-educativas-municipales-2024/datapackage.yaml
    sha256: ebf18b2e4f9cb6298e5076b5bcb0143f688c14b3308b9f225867dd297a76000f
  distributions:
  - path: /nodes/infraestructuras-educativas-municipales-2024/data.csv
    sha256: d35d775565f5f28c5de19005d5bedcb1a6c62b9c1d028a728ad948ef5d60849f
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
---

# INFRAESTRUCTURAS EDUCATIVAS Y MATRÍCULA ESCOLAR POR MACRODISTRITO, 2024

Relevamiento censal de 427 centros y unidades educativas por macrodistrito, turno, tipo de infraestructura y matrícula inicial, primaria y secundaria.[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Educación y Desarrollo Humano
- **Entidad custodia / fuente:** GAMLP — Dirección de Educación y Desarrollo Humano (DEDH)
- **Origen:** Datatón La Paz 2026 Punto Cero.[^dataton-lapaz-2026]
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/infraestructuras-educativas-municipales-2024/datapackage.yaml) y [`data.csv`](../nodes/infraestructuras-educativas-municipales-2024/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/infraestructuras-educativas-municipales-2024/datapackage.yaml`).
[^dataton-lapaz-2026]: Colección Datatón La Paz 2026 Punto Cero.
