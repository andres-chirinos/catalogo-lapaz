---
type: Dataset
title: TIEMPO DE ACTIVACIÓN PARA LA ATENCIÓN DE CASOS SOLICITADOS (1) SEMA 165
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: TIEMPO DE ACTIVACIÓN PARA LA ATENCIÓN DE CASOS SOLICITADOS
  (1) SEMA 165, GESTIONES 2010 - 2021 (p) ((En número y porcentaje)). Fuente: Secretaría Municipal de
  Desarrollo Humano - Dirección de Salud y Deportes.'
resource: /nodes/c172-tiempo-de-activacion-para-la-atencion-de-casos-solicitados-1-sema-165/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c172-tiempo-de-activacion-para-la-atencion-de-casos-solicitados-1-sema-165/datapackage.yaml
  title: Contrato Frictionless Data Package de TIEMPO DE ACTIVACIÓN PARA LA ATENCIÓN DE CASOS SOLICITADOS
    (1) SEMA 165
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=172&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=172
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c172-tiempo-de-activacion-para-la-atencion-de-casos-solicitados-1-sema-165/datapackage.yaml
    sha256: 17da8b2c4f259f5e4e0a3b3b99a69d985f3f0b949fe1eef0c7ae1a254dc83a5b
  distributions:
  - path: /nodes/c172-tiempo-de-activacion-para-la-atencion-de-casos-solicitados-1-sema-165/data.csv
    sha256: f87c5f760ad4d2d4e05bb7afa587b74eee6ee76ab3d963fd2efe651d318ebfc2
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# TIEMPO DE ACTIVACIÓN PARA LA ATENCIÓN DE CASOS SOLICITADOS (1) SEMA 165

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: TIEMPO DE ACTIVACIÓN PARA LA ATENCIÓN DE CASOS SOLICITADOS (1) SEMA 165, GESTIONES 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `172` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes
- **Unidad de medida:** (En número y porcentaje)
- **Última actualización SIT:** `2026-06-03T19:22:23.279Z`
- **Registros extraídos:** 160 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c172-tiempo-de-activacion-para-la-atencion-de-casos-solicitados-1-sema-165/datapackage.yaml) y [`data.csv`](../nodes/c172-tiempo-de-activacion-para-la-atencion-de-casos-solicitados-1-sema-165/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) El tiempo de activación del servicio se refiere al tiempo que transcurre desde que se descuelga el teléfono al usuario hasta que se activa la unidad (Se envía la ambulancia al destino solicitado), el parámetro aceptable se encuentra dentro de los 30 segundos y se espera que mínimamente el 90% de los servicios sean activados en 30 o menos segundos

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c172-tiempo-de-activacion-para-la-atencion-de-casos-solicitados-1-sema-165/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=172&o=c`, API `GET cuadro/172`).
