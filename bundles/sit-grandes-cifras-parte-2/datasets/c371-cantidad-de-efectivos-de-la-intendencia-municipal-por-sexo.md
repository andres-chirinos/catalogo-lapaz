---
type: Dataset
title: CANTIDAD DE EFECTIVOS DE LA INTENDENCIA MUNICIPAL POR SEXO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NÚMERO DE EFECTIVOS DE LA INTENDENCIA MUNICIPAL POR
  SEXO, 2010 - 2021 (p) ((En número de funcionarios)). Fuente: Despacho Alcalde Municipal - Intendencia
  Municipal.'
resource: /nodes/c371-cantidad-de-efectivos-de-la-intendencia-municipal-por-sexo/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c371-cantidad-de-efectivos-de-la-intendencia-municipal-por-sexo/datapackage.yaml
  title: Contrato Frictionless Data Package de CANTIDAD DE EFECTIVOS DE LA INTENDENCIA MUNICIPAL POR SEXO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=371&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=371
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c371-cantidad-de-efectivos-de-la-intendencia-municipal-por-sexo/datapackage.yaml
    sha256: e89fd648bc375d8e8be89201540f391ed98ea0d477228d255e1f392740fd2f87
  distributions:
  - path: /nodes/c371-cantidad-de-efectivos-de-la-intendencia-municipal-por-sexo/data.csv
    sha256: 08648b40665f2bf74fa4172aaaac23e0bb87aae1e608129f8522875669bfe9d3
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CANTIDAD DE EFECTIVOS DE LA INTENDENCIA MUNICIPAL POR SEXO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NÚMERO DE EFECTIVOS DE LA INTENDENCIA MUNICIPAL POR SEXO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `371` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Despacho Alcalde Municipal - Intendencia Municipal
- **Unidad de medida:** (En número de funcionarios)
- **Última actualización SIT:** `2026-09-07T21:54:04.237Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c371-cantidad-de-efectivos-de-la-intendencia-municipal-por-sexo/datapackage.yaml) y [`data.csv`](../nodes/c371-cantidad-de-efectivos-de-la-intendencia-municipal-por-sexo/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Los contratos de personal no fueron continuos; por tanto se tomo el número de hombres y mujeres de la última Orden de Servicio GAMLP/SMDE/IM N° 165/23 (Referencia: Rotación de personal)
- (2) En la gestión 2024 la Intendencia Municipal pasa a depender de las Subalcaldías, convirtiéndose de esta manera en Intendencia Municipal Macrodistrital
- (3) A partir de la gestión 2025 por Decreto Municipal Nro. 14/2025 de fecha 18/06/2025, las siete unidades de Intendencias Macrodistritales pasan a depender de la Dirección Municipal de Gobernabilidad y a habilitarse una Intendencia Municipal

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c371-cantidad-de-efectivos-de-la-intendencia-municipal-por-sexo/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=371&o=c`, API `GET cuadro/371`).
