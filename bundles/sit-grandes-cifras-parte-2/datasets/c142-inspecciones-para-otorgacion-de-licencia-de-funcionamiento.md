---
type: Dataset
title: INSPECCIONES PARA OTORGACIÓN DE LICENCIA DE FUNCIONAMIENTO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INSPECCIONES PARA OTORGACIÓN DE LICENCIA DE FUNCIONAMIENTO,
  2010 - 2021 (p) ((En número de inspecciones)). Fuente: Secretaría Municipal de Desarrollo Humano - Dirección
  de Salud y Deportes.'
resource: /nodes/c142-inspecciones-para-otorgacion-de-licencia-de-funcionamiento/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c142-inspecciones-para-otorgacion-de-licencia-de-funcionamiento/datapackage.yaml
  title: Contrato Frictionless Data Package de INSPECCIONES PARA OTORGACIÓN DE LICENCIA DE FUNCIONAMIENTO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=142&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=142
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c142-inspecciones-para-otorgacion-de-licencia-de-funcionamiento/datapackage.yaml
    sha256: d581cbb91c40d8b8f2ec10af27c63e0c106c1455f4a282ad7a701b790a09f0ec
  distributions:
  - path: /nodes/c142-inspecciones-para-otorgacion-de-licencia-de-funcionamiento/data.csv
    sha256: 875b0e392af34a5d884e8b71d3499a31d9bc57d16e286141ea39078790ecde41
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INSPECCIONES PARA OTORGACIÓN DE LICENCIA DE FUNCIONAMIENTO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INSPECCIONES PARA OTORGACIÓN DE LICENCIA DE FUNCIONAMIENTO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `142` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes
- **Unidad de medida:** (En número de inspecciones)
- **Última actualización SIT:** `2026-05-26T15:48:20.209Z`
- **Registros extraídos:** 192 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c142-inspecciones-para-otorgacion-de-licencia-de-funcionamiento/datapackage.yaml) y [`data.csv`](../nodes/c142-inspecciones-para-otorgacion-de-licencia-de-funcionamiento/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Durante los meses de noviembre y diciembre no se atendieron solicitudes por refacción del laboratorio

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c142-inspecciones-para-otorgacion-de-licencia-de-funcionamiento/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=142&o=c`, API `GET cuadro/142`).
