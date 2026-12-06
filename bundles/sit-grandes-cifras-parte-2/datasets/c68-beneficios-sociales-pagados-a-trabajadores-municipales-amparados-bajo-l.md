---
type: Dataset
title: BENEFICIOS SOCIALES PAGADOS A TRABAJADORES MUNICIPALES AMPARADOS BAJO LA LEY GENERAL DEL TRABAJO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: BENEFICIOS SOCIALES PAGADOS A TRABAJADORES MUNICIPALES
  AMPARADOS BAJO LA LEY GENERAL DEL TRABAJO, 2010 - 2021 (p) ((En número de casos y en bolivianos)). Fuente:
  Secretaría Municipal de Administración y Finanzas - Dirección de Gestión de Recursos Humanos.'
resource: /nodes/c68-beneficios-sociales-pagados-a-trabajadores-municipales-amparados-bajo-l/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c68-beneficios-sociales-pagados-a-trabajadores-municipales-amparados-bajo-l/datapackage.yaml
  title: Contrato Frictionless Data Package de BENEFICIOS SOCIALES PAGADOS A TRABAJADORES MUNICIPALES
    AMPARADOS BAJO LA LEY GENERAL DEL TRABAJO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=68&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=68
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c68-beneficios-sociales-pagados-a-trabajadores-municipales-amparados-bajo-l/datapackage.yaml
    sha256: e0f78ad310baacf0d1d97b7852216da387f1df3c92be4acff60619ba179d0aa0
  distributions:
  - path: /nodes/c68-beneficios-sociales-pagados-a-trabajadores-municipales-amparados-bajo-l/data.csv
    sha256: 23d556414ffd89d925295b1f57b43dd789291d32a2c3015b60d54289af87ceca
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# BENEFICIOS SOCIALES PAGADOS A TRABAJADORES MUNICIPALES AMPARADOS BAJO LA LEY GENERAL DEL TRABAJO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: BENEFICIOS SOCIALES PAGADOS A TRABAJADORES MUNICIPALES AMPARADOS BAJO LA LEY GENERAL DEL TRABAJO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `68` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Administración y Finanzas - Dirección de Gestión de Recursos Humanos
- **Unidad de medida:** (En número de casos y en bolivianos)
- **Última actualización SIT:** `2026-10-29T01:23:53.272Z`
- **Registros extraídos:** 128 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c68-beneficios-sociales-pagados-a-trabajadores-municipales-amparados-bajo-l/datapackage.yaml) y [`data.csv`](../nodes/c68-beneficios-sociales-pagados-a-trabajadores-municipales-amparados-bajo-l/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c68-beneficios-sociales-pagados-a-trabajadores-municipales-amparados-bajo-l/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=68&o=c`, API `GET cuadro/68`).
