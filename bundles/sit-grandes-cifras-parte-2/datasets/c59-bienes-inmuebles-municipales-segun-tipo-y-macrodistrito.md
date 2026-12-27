---
type: Dataset
title: BIENES INMUEBLES MUNICIPALES SEGÚN TIPO Y MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: BIENES INMUEBLES MUNICIPALES SEGÚN TIPO Y MACRODISTRITO,
  2010 - 2021 (p) ((En cantidad y en bolivianos)). Fuente: Secretaría Municipal de Administración y Finanzas-
  Dirección de Administración General.'
resource: /nodes/c59-bienes-inmuebles-municipales-segun-tipo-y-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c59-bienes-inmuebles-municipales-segun-tipo-y-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de BIENES INMUEBLES MUNICIPALES SEGÚN TIPO Y MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=59&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=59
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c59-bienes-inmuebles-municipales-segun-tipo-y-macrodistrito/datapackage.yaml
    sha256: 7f9905e9b68de384a8e77ed40a9c0ec232854e2c807ed98c74bfd0ee245c8147
  distributions:
  - path: /nodes/c59-bienes-inmuebles-municipales-segun-tipo-y-macrodistrito/data.csv
    sha256: 702e3ea5334acd94b663f567a4e1ebbcc56d4d7292d97fba3f8c04a2f60ae52e
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# BIENES INMUEBLES MUNICIPALES SEGÚN TIPO Y MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: BIENES INMUEBLES MUNICIPALES SEGÚN TIPO Y MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `59` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Administración y Finanzas- Dirección de Administración General
- **Unidad de medida:** (En cantidad y en bolivianos)
- **Última actualización SIT:** `2026-09-10T21:40:23.714Z`
- **Registros extraídos:** 288 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c59-bienes-inmuebles-municipales-segun-tipo-y-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c59-bienes-inmuebles-municipales-segun-tipo-y-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: El cuadro refleja los gastos realizados en la construcciones de obras de domino privado (equipamientos) tales como: edificios para oficinas publicas, escuelas, hospitales y otras edificaciones destinadas al desarrollo de actividades comerciales, industriales y de servicios
- Nota 2: Dominio privado, se refieren a interveciones realizadas en obras de escuelas, merados, mingitorios, módulos policiales, campos deportivos, sedes sociales, etc. Dominio público se refiere a la inversión realizada en calles, puentes, plazas, etc., todo aquello a lo que las personas tiene acceso público

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c59-bienes-inmuebles-municipales-segun-tipo-y-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=59&o=c`, API `GET cuadro/59`).
