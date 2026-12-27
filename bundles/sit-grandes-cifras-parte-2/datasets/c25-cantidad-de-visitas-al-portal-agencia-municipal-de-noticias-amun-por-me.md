---
type: Dataset
title: CANTIDAD DE VISITAS AL PORTAL AGENCIA MUNICIPAL DE NOTICIAS (AMUN) POR MES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NÚMERO DE VISITAS EN PORTAL AGENCIA MUNICIPAL DE
  NOTICIAS (AMN) POR MES, 2019 - 2021 (p) ((En número)). Fuente: Despacho Alcalde Municipal - Dirección
  de Comunicación.'
resource: /nodes/c25-cantidad-de-visitas-al-portal-agencia-municipal-de-noticias-amun-por-me/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c25-cantidad-de-visitas-al-portal-agencia-municipal-de-noticias-amun-por-me/datapackage.yaml
  title: Contrato Frictionless Data Package de CANTIDAD DE VISITAS AL PORTAL AGENCIA MUNICIPAL DE NOTICIAS
    (AMUN) POR MES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=25&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=25
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c25-cantidad-de-visitas-al-portal-agencia-municipal-de-noticias-amun-por-me/datapackage.yaml
    sha256: 31e0cc51ade008d9bf1b822174d22514101a80a750bbdbb0725f1c6e4941903b
  distributions:
  - path: /nodes/c25-cantidad-de-visitas-al-portal-agencia-municipal-de-noticias-amun-por-me/data.csv
    sha256: f1b8ce0121aea5c00b65785cdca5b574124cb115afa235f9126aea89438ff1cc
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2019-01-01'
      end: '2025-12-31'
---

# CANTIDAD DE VISITAS AL PORTAL AGENCIA MUNICIPAL DE NOTICIAS (AMUN) POR MES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NÚMERO DE VISITAS EN PORTAL AGENCIA MUNICIPAL DE NOTICIAS (AMN) POR MES, 2019 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `25` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Despacho Alcalde Municipal - Dirección de Comunicación
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-11T22:16:52.561Z`
- **Registros extraídos:** 84 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c25-cantidad-de-visitas-al-portal-agencia-municipal-de-noticias-amun-por-me/datapackage.yaml) y [`data.csv`](../nodes/c25-cantidad-de-visitas-al-portal-agencia-municipal-de-noticias-amun-por-me/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: A partir del 19 de noviembre de la gestión 2021, cambia la sigla AMN a AMUN (Agencia Municipal de Noticias)

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c25-cantidad-de-visitas-al-portal-agencia-municipal-de-noticias-amun-por-me/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=25&o=c`, API `GET cuadro/25`).
