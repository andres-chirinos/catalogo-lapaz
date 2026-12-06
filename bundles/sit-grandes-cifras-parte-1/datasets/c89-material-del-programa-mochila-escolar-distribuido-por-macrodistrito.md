---
type: Dataset
title: MATERIAL DEL PROGRAMA "MOCHILA ESCOLAR" DISTRIBUIDO POR MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: MATERIAL DEL PROGRAMA "MOCHILA ESCOLAR" DISTRIBUIDO
  POR MACRODISTRITO, 2020 ((En número)). Fuente: Secretaría Municipal de Desarrollo Humano - Dirección
  de Educación.'
resource: /nodes/c89-material-del-programa-mochila-escolar-distribuido-por-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c89-material-del-programa-mochila-escolar-distribuido-por-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de MATERIAL DEL PROGRAMA "MOCHILA ESCOLAR" DISTRIBUIDO POR
    MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=89&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=89
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c89-material-del-programa-mochila-escolar-distribuido-por-macrodistrito/datapackage.yaml
    sha256: 1da49a1c16377ba28b0a63677b4444053a0abaace76b2fd9efe79f1ba8324f1e
  distributions:
  - path: /nodes/c89-material-del-programa-mochila-escolar-distribuido-por-macrodistrito/data.csv
    sha256: 01d0da947149aa06f980380357efe40ee901813e884edc40f0a7589ab2850cfa
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2020-01-01'
      end: '2020-12-31'
---

# MATERIAL DEL PROGRAMA "MOCHILA ESCOLAR" DISTRIBUIDO POR MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: MATERIAL DEL PROGRAMA "MOCHILA ESCOLAR" DISTRIBUIDO POR MACRODISTRITO, 2020.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `89` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Educación
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-11-24T19:00:41.803Z`
- **Registros extraídos:** 67 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c89-material-del-programa-mochila-escolar-distribuido-por-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c89-material-del-programa-mochila-escolar-distribuido-por-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Para las gestiones 2021 y 2022 debido al recorte presupuestario, no se cuenta con la ejecución correspondiente
- Nota 2: En la gestión 2023 la entrega comprendió una diversidad de materiales educativos, mientras que en la gestión 2024 el beneficio de focalizó en la mochila escolar
- Nota 3: En la gestión 2025 la entrega de material educativo y mochila escolar priorizó la atención a la unidades educativas del área urbana
- CEA: Centro de Educación Alternativa
- CEE: Centro de Educación Alternativa

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c89-material-del-programa-mochila-escolar-distribuido-por-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=89&o=c`, API `GET cuadro/89`).
