---
type: Dataset
title: 'CIUDADANÍA DIGITAL: AUTENTICACIONES EXITOSAS POR SISTEMA DEL ESTADO Y AÑO'
description: Registro de transacciones y autenticaciones exitosas en plataformas de gobierno electrónico
  y trámites digitales de la ciudadanía.
resource: /nodes/ciudadania-digital-autenticaciones-por-sistema-y-ano/data.csv
tags:
- bolivia
- lapaz
- gobierno-digital
- dataton
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/ciudadania-digital-autenticaciones-por-sistema-y-ano/datapackage.yaml
  title: 'Contrato Frictionless Data Package de CIUDADANÍA DIGITAL: AUTENTICACIONES EXITOSAS POR SISTEMA
    DEL ESTADO Y AÑO'
- id: dataton-lapaz-2026
  resource: https://datosbolivia.github.io/lapaz/
  title: Datatón La Paz 2026 Punto Cero
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:15:43Z'
x-odkn:
  coverage:
    temporal:
      start: '2020-01-01'
      end: '2024-12-31'
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/ciudadania-digital-autenticaciones-por-sistema-y-ano/datapackage.yaml
    sha256: 05902739795fd3c63a2df30b4017444c8e543ea9e1907fb1abdcee44b38efa59
  distributions:
  - path: /nodes/ciudadania-digital-autenticaciones-por-sistema-y-ano/data.csv
    sha256: a1e352434ea45ee48e7d65f7655e49b0d62026327ecd2d2b91072ea8e85d305b
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
---

# CIUDADANÍA DIGITAL: AUTENTICACIONES EXITOSAS POR SISTEMA DEL ESTADO Y AÑO

Registro de transacciones y autenticaciones exitosas en plataformas de gobierno electrónico y trámites digitales de la ciudadanía.[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Innovación y Gobierno Digital
- **Entidad custodia / fuente:** AGETIC — Agencia de Gobierno Electrónico y Tecnologías de Información
- **Origen:** Datatón La Paz 2026 Punto Cero.[^dataton-lapaz-2026]
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/ciudadania-digital-autenticaciones-por-sistema-y-ano/datapackage.yaml) y [`data.csv`](../nodes/ciudadania-digital-autenticaciones-por-sistema-y-ano/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/ciudadania-digital-autenticaciones-por-sistema-y-ano/datapackage.yaml`).
[^dataton-lapaz-2026]: Colección Datatón La Paz 2026 Punto Cero.
