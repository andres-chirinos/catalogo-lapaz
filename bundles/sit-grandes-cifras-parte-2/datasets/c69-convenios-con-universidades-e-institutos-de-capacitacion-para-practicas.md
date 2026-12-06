---
type: Dataset
title: CONVENIOS CON UNIVERSIDADES E INSTITUTOS DE CAPACITACIÓN PARA PRÁCTICAS PRE - PROFESIONALES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CONVENIOS CON UNIVERSIDADES E INSTITUTOS DE CAPACITACIÓN
  PARA PRÁCTICAS PRE - PROFESIONALES, 2010 - 2021 (p) ((En número de convenios)). Fuente: Secretaría Municipal
  de Administración y Finanzas - Dirección de Gestión de Recursos Humanos.'
resource: /nodes/c69-convenios-con-universidades-e-institutos-de-capacitacion-para-practicas/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c69-convenios-con-universidades-e-institutos-de-capacitacion-para-practicas/datapackage.yaml
  title: Contrato Frictionless Data Package de CONVENIOS CON UNIVERSIDADES E INSTITUTOS DE CAPACITACIÓN
    PARA PRÁCTICAS PRE - PROFESIONALES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=69&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=69
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c69-convenios-con-universidades-e-institutos-de-capacitacion-para-practicas/datapackage.yaml
    sha256: 0d9db5e41daf8d29392556615221ccf2dff89a6c55788b2d4b8f2e47aa8432e7
  distributions:
  - path: /nodes/c69-convenios-con-universidades-e-institutos-de-capacitacion-para-practicas/data.csv
    sha256: bd58a91ed19fe1848a4febfc68413e367c13d35088e6b8895e2276c786f42c43
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CONVENIOS CON UNIVERSIDADES E INSTITUTOS DE CAPACITACIÓN PARA PRÁCTICAS PRE - PROFESIONALES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CONVENIOS CON UNIVERSIDADES E INSTITUTOS DE CAPACITACIÓN PARA PRÁCTICAS PRE - PROFESIONALES, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `69` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Administración y Finanzas - Dirección de Gestión de Recursos Humanos
- **Unidad de medida:** (En número de convenios)
- **Última actualización SIT:** `2026-10-21T23:31:31.839Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c69-convenios-con-universidades-e-institutos-de-capacitacion-para-practicas/datapackage.yaml) y [`data.csv`](../nodes/c69-convenios-con-universidades-e-institutos-de-capacitacion-para-practicas/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c69-convenios-con-universidades-e-institutos-de-capacitacion-para-practicas/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=69&o=c`, API `GET cuadro/69`).
