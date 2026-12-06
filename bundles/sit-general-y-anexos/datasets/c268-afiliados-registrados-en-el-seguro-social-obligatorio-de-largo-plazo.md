---
type: Dataset
title: AFILIADOS REGISTRADOS EN EL SEGURO SOCIAL OBLIGATORIO DE LARGO PLAZO
description: 'BOLIVIA: AFILIADOS REGISTRADOS EN EL SEGURO SOCIAL OBLIGATORIO DE LARGO PLAZO, 2010 - 2021
  (p) ((En número de afiliados)). Fuente: Gestora Pública de la Seguridad Social de Largo Plazo.'
resource: /nodes/c268-afiliados-registrados-en-el-seguro-social-obligatorio-de-largo-plazo/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c268-afiliados-registrados-en-el-seguro-social-obligatorio-de-largo-plazo/datapackage.yaml
  title: Contrato Frictionless Data Package de AFILIADOS REGISTRADOS EN EL SEGURO SOCIAL OBLIGATORIO DE
    LARGO PLAZO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=268&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=268
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c268-afiliados-registrados-en-el-seguro-social-obligatorio-de-largo-plazo/datapackage.yaml
    sha256: 4ac06bccc13173b583791baec46e3a8ad3b1c7b6dd21f637624cfc2bf4509f5c
  distributions:
  - path: /nodes/c268-afiliados-registrados-en-el-seguro-social-obligatorio-de-largo-plazo/data.csv
    sha256: 3350cec24c1eab0d34a9ed37affe49652477fc802b60776efd447d7296b8cfc5
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# AFILIADOS REGISTRADOS EN EL SEGURO SOCIAL OBLIGATORIO DE LARGO PLAZO

BOLIVIA: AFILIADOS REGISTRADOS EN EL SEGURO SOCIAL OBLIGATORIO DE LARGO PLAZO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `268` (Capítulo 2: Información General)
- **Fuente institucional:** Gestora Pública de la Seguridad Social de Largo Plazo
- **Unidad de medida:** (En número de afiliados)
- **Última actualización SIT:** `2026-11-11T22:51:11.238Z`
- **Registros extraídos:** 48 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c268-afiliados-registrados-en-el-seguro-social-obligatorio-de-largo-plazo/datapackage.yaml) y [`data.csv`](../nodes/c268-afiliados-registrados-en-el-seguro-social-obligatorio-de-largo-plazo/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: En cumplimiento al Decreto Supremo Nº 4585 de 15 de septiembre de 2021, a partir del mes de septiembre del 2022 la Gestora Pública de la Seguridad Social de Largo Plazo comenzó con las operaciones de administración de los fondos de pensiones de los nuevos aportantes del Sistema Integral de Pensiones de manera parcial y a partir del 15 de mayo de 2023 de manera total
- AFP: Administradora de Fondo de Pensiones
- BBVA: Banco Bilbao Vizcaya Argentaria
- S.A.: Sociedad Anónima

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c268-afiliados-registrados-en-el-seguro-social-obligatorio-de-largo-plazo/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=268&o=c`, API `GET cuadro/268`).
