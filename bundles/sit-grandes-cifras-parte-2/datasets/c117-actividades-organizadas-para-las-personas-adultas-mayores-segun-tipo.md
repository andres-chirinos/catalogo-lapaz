---
type: Dataset
title: ACTIVIDADES ORGANIZADAS PARA LAS PERSONAS ADULTAS MAYORES SEGÚN TIPO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ACTIVIDADES ORGANIZADAS PARA LAS PERSONAS ADULTAS
  MAYORES SEGÚN TIPO, 2010 - 2021 (p) ((En número de participantes)). Fuente: Secretaria Municipal de
  Desarrollo Humano -Dirección de Atención Social Integral -Unidad del Adulto Mayor.'
resource: /nodes/c117-actividades-organizadas-para-las-personas-adultas-mayores-segun-tipo/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c117-actividades-organizadas-para-las-personas-adultas-mayores-segun-tipo/datapackage.yaml
  title: Contrato Frictionless Data Package de ACTIVIDADES ORGANIZADAS PARA LAS PERSONAS ADULTAS MAYORES
    SEGÚN TIPO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=117&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=117
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c117-actividades-organizadas-para-las-personas-adultas-mayores-segun-tipo/datapackage.yaml
    sha256: 356ae8a4c76a32f95f309af81f12fa61dde493fe9b813da9600d594d8be68484
  distributions:
  - path: /nodes/c117-actividades-organizadas-para-las-personas-adultas-mayores-segun-tipo/data.csv
    sha256: 614a1e45aeba5f28b3f131138941d03beede8207c840074be642fe83685c8fb5
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# ACTIVIDADES ORGANIZADAS PARA LAS PERSONAS ADULTAS MAYORES SEGÚN TIPO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ACTIVIDADES ORGANIZADAS PARA LAS PERSONAS ADULTAS MAYORES SEGÚN TIPO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `117` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral -Unidad del Adulto Mayor
- **Unidad de medida:** (En número de participantes)
- **Última actualización SIT:** `2026-09-30T14:06:54.907Z`
- **Registros extraídos:** 176 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c117-actividades-organizadas-para-las-personas-adultas-mayores-segun-tipo/datapackage.yaml) y [`data.csv`](../nodes/c117-actividades-organizadas-para-las-personas-adultas-mayores-segun-tipo/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Desde la gestión 2024, la Unidad del Adulto Mayor se descentraliza de la Unidad de Personas con Discapacidad, como unidad independiente
- PAM: Personas Adultas Mayores

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c117-actividades-organizadas-para-las-personas-adultas-mayores-segun-tipo/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=117&o=c`, API `GET cuadro/117`).
