---
type: Dataset
title: CANTIDAD DE GANADO FAENEADO EN EL MATADERO MUNICIPAL POR MES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CANTIDAD DE GANADO FAENEADO EN EL MATADERO MUNICIPAL
  SÉGUN MES, 2010 - 2021 (p) ((En número de cabeza de ganado)). Fuente: Secretaría Ejecutiva Municipal
  - Centro Municipal de Faeno.'
resource: /nodes/c42-cantidad-de-ganado-faeneado-en-el-matadero-municipal-por-mes/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c42-cantidad-de-ganado-faeneado-en-el-matadero-municipal-por-mes/datapackage.yaml
  title: Contrato Frictionless Data Package de CANTIDAD DE GANADO FAENEADO EN EL MATADERO MUNICIPAL POR
    MES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=42&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=42
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c42-cantidad-de-ganado-faeneado-en-el-matadero-municipal-por-mes/datapackage.yaml
    sha256: b8fe3233ac882e4051cfba73a20abe79fdb8c120dfe909d9ba4aeb4103ae9da7
  distributions:
  - path: /nodes/c42-cantidad-de-ganado-faeneado-en-el-matadero-municipal-por-mes/data.csv
    sha256: aa3dd95735ebd519bd34397f53d268c41175d332ec4d9e25eb82ec107ab5bb6b
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CANTIDAD DE GANADO FAENEADO EN EL MATADERO MUNICIPAL POR MES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CANTIDAD DE GANADO FAENEADO EN EL MATADERO MUNICIPAL SÉGUN MES, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `42` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Ejecutiva Municipal - Centro Municipal de Faeno
- **Unidad de medida:** (En número de cabeza de ganado)
- **Última actualización SIT:** `2026-11-13T13:27:47.628Z`
- **Registros extraídos:** 264 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c42-cantidad-de-ganado-faeneado-en-el-matadero-municipal-por-mes/datapackage.yaml) y [`data.csv`](../nodes/c42-cantidad-de-ganado-faeneado-en-el-matadero-municipal-por-mes/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Hasta la gestión 2006 la información fue provista por el Sistema de Regulación Municipal
- Nota 2: A partir del mes de junio de 2015, el Centro Municipal de Faeno, pasó a depender de la Dirección de Empresas y Servicios Públicos
- Nota 3: A partir de la gestión 2017 el Centro Municipal de Faeno pasó a depender de la Dirección de Empresas, Entidades y Servicios Públicos
- Nota 4: A partir de la gestión 2022 el Centro Municipal de Faeno pasó a depender de la Dirección de Competitividad e Inversiones de la Secretaría Municipal de Desarrollo Económico
- Nota 5: A partir de la gestión 2023 el Centro Municipal de Faeno tiene dependencia funcional de la Secretaría Municipal de Desarrollo Económico
- Nota 6: A partir de la gestión 2025 mediante Decreto Municipal Nº 14/2025 del 18 de junio de 2025, el Centro Municipal de Faeno pasó a depender de la Secretaría Ejecutiva Municipal

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c42-cantidad-de-ganado-faeneado-en-el-matadero-municipal-por-mes/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=42&o=c`, API `GET cuadro/42`).
