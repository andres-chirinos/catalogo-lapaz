---
type: Dataset
title: PROCESOS DE FISCALIZACIÓN TERRITORIAL INICIADOS SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PROCESOS DE FISCALIZACIÓN DE OBRAS REALIZADAS SEGÚN
  MACRODISTRITO, 2010 - 2021 (p) ((En número de procesos)). Fuente: Subalcaldías.'
resource: /nodes/c580-procesos-de-fiscalizacion-territorial-iniciados-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c580-procesos-de-fiscalizacion-territorial-iniciados-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de PROCESOS DE FISCALIZACIÓN TERRITORIAL INICIADOS SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=580&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=580
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c580-procesos-de-fiscalizacion-territorial-iniciados-segun-macrodistrito/datapackage.yaml
    sha256: b07b70e6e35696b635de96eb8d448ce6122ecadb25642bd86ec36dea1b67eec0
  distributions:
  - path: /nodes/c580-procesos-de-fiscalizacion-territorial-iniciados-segun-macrodistrito/data.csv
    sha256: 21c7e9f2e3f7d86eb9f4281ad3aeb8b858bfca230db4a633d0114b26f67a4624
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PROCESOS DE FISCALIZACIÓN TERRITORIAL INICIADOS SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PROCESOS DE FISCALIZACIÓN DE OBRAS REALIZADAS SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `580` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Subalcaldías
- **Unidad de medida:** (En número de procesos)
- **Última actualización SIT:** `2026-09-11T21:09:13.105Z`
- **Registros extraídos:** 128 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c580-procesos-de-fiscalizacion-territorial-iniciados-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c580-procesos-de-fiscalizacion-territorial-iniciados-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Se aclara que la Unidad de Fiscalización Territorial y Defensa de la Propiedad Municipal realiza la fiscalización a construcción de viviendas fuera de norma y no así la fiscalización de obras
- Nota 2: Se aclara que desde la gestión 2021 se consideran los procesos de fiscalización territorial iniciados por gestión
- Nota 3: Desde la Gestión 2023 se cambio el título del cuadro a: Procesos de Fiscalización Territorial Iniciados según Macrodistrito
- n.d.: No disponible

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c580-procesos-de-fiscalizacion-territorial-iniciados-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=580&o=c`, API `GET cuadro/580`).
