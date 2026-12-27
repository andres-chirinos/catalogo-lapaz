---
type: Dataset
title: TASA DE ACCIDENTES DE FUNCIONARIOS MUNICIPALES POR TIPO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: TASA DE ACCIDENTES DE FUNCIONARIOS MUNICIPALES POR
  TIPO, 2010 - 2021 (p) ((En porcentaje)). Fuente: Secretaría Municipal de Administración y Finanzas -
  Dirección de Gestión de Recursos Humanos.'
resource: /nodes/c72-tasa-de-accidentes-de-funcionarios-municipales-por-tipo/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c72-tasa-de-accidentes-de-funcionarios-municipales-por-tipo/datapackage.yaml
  title: Contrato Frictionless Data Package de TASA DE ACCIDENTES DE FUNCIONARIOS MUNICIPALES POR TIPO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=72&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=72
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c72-tasa-de-accidentes-de-funcionarios-municipales-por-tipo/datapackage.yaml
    sha256: d57ee97ca26052ff56cc927bd9b653ff8239f47abd9dbe05074e6be7c51fe64b
  distributions:
  - path: /nodes/c72-tasa-de-accidentes-de-funcionarios-municipales-por-tipo/data.csv
    sha256: 814320e6983c5d382e1e139000243e9499291e845bcd776e229b7925f394fd83
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# TASA DE ACCIDENTES DE FUNCIONARIOS MUNICIPALES POR TIPO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: TASA DE ACCIDENTES DE FUNCIONARIOS MUNICIPALES POR TIPO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `72` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Administración y Finanzas - Dirección de Gestión de Recursos Humanos
- **Unidad de medida:** (En porcentaje)
- **Última actualización SIT:** `2026-10-21T23:31:49.524Z`
- **Registros extraídos:** 64 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c72-tasa-de-accidentes-de-funcionarios-municipales-por-tipo/datapackage.yaml) y [`data.csv`](../nodes/c72-tasa-de-accidentes-de-funcionarios-municipales-por-tipo/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c72-tasa-de-accidentes-de-funcionarios-municipales-por-tipo/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=72&o=c`, API `GET cuadro/72`).
