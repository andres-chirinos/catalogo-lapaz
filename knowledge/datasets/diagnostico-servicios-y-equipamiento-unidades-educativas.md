---
type: Dataset
title: DIAGNÓSTICO DE SERVICIOS BÁSICOS, COMPUTACIÓN Y ESTADO EDILICIO EN UNIDADES EDUCATIVAS
description: Diagnóstico de 211 unidades educativas sobre cobertura de laboratorios de computación, acceso
  a internet, agua potable, saneamiento, rutas de evacuación y necesidades físicas.
resource: /nodes/diagnostico-servicios-y-equipamiento-unidades-educativas/data.csv
tags:
- lapaz
- gamlp
- educacion
- computacion
- dataton
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/diagnostico-servicios-y-equipamiento-unidades-educativas/datapackage.yaml
  title: Contrato Frictionless Data Package de DIAGNÓSTICO DE SERVICIOS BÁSICOS, COMPUTACIÓN Y ESTADO
    EDILICIO EN UNIDADES EDUCATIVAS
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
    path: /nodes/diagnostico-servicios-y-equipamiento-unidades-educativas/datapackage.yaml
    sha256: 0fc0c08cfe347e28b1477a35c14e5ba8cfd5d5ee0d6ec157ece2ac1b6613212e
  distributions:
  - path: /nodes/diagnostico-servicios-y-equipamiento-unidades-educativas/data.csv
    sha256: d48b0e8277e4531d49c39daf4f027e3702ed65585fab01b24785e476ea3c429b
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
---

# DIAGNÓSTICO DE SERVICIOS BÁSICOS, COMPUTACIÓN Y ESTADO EDILICIO EN UNIDADES EDUCATIVAS

Diagnóstico de 211 unidades educativas sobre cobertura de laboratorios de computación, acceso a internet, agua potable, saneamiento, rutas de evacuación y necesidades físicas.[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Educación y Desarrollo Humano
- **Entidad custodia / fuente:** GAMLP — Dirección de Educación y Desarrollo Humano (DEDH)
- **Origen:** Datatón La Paz 2026 Punto Cero.[^dataton-lapaz-2026]
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/diagnostico-servicios-y-equipamiento-unidades-educativas/datapackage.yaml) y [`data.csv`](../nodes/diagnostico-servicios-y-equipamiento-unidades-educativas/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/diagnostico-servicios-y-equipamiento-unidades-educativas/datapackage.yaml`).
[^dataton-lapaz-2026]: Colección Datatón La Paz 2026 Punto Cero.
