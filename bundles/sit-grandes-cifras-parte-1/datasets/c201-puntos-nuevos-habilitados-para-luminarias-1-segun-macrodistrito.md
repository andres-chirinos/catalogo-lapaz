---
type: Dataset
title: PUNTOS NUEVOS HABILITADOS PARA LUMINARIAS (1) SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PUNTOS NUEVOS HABILITADOS PARA LUMINARIAS SEGÚN MACRODISTRITO,
  2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Infraestructura Pública - Dirección de
  Mantenimiento.'
resource: /nodes/c201-puntos-nuevos-habilitados-para-luminarias-1-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c201-puntos-nuevos-habilitados-para-luminarias-1-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de PUNTOS NUEVOS HABILITADOS PARA LUMINARIAS (1) SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=201&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=201
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c201-puntos-nuevos-habilitados-para-luminarias-1-segun-macrodistrito/datapackage.yaml
    sha256: a5bb5d4db59dd792b03313a9e3d66ba94ab990f9a08e175fc77d6ab950128d8c
  distributions:
  - path: /nodes/c201-puntos-nuevos-habilitados-para-luminarias-1-segun-macrodistrito/data.csv
    sha256: fba561fb546a2be7d38e767bec89590417946c8989e8f87f63835e7f81df2b94
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PUNTOS NUEVOS HABILITADOS PARA LUMINARIAS (1) SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PUNTOS NUEVOS HABILITADOS PARA LUMINARIAS SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `201` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Infraestructura Pública - Dirección de Mantenimiento
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-10-29T19:54:31.378Z`
- **Registros extraídos:** 128 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c201-puntos-nuevos-habilitados-para-luminarias-1-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c201-puntos-nuevos-habilitados-para-luminarias-1-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Cantidad de luminarias nuevas instaladas con diseños de mejoramiento y ampliación

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c201-puntos-nuevos-habilitados-para-luminarias-1-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=201&o=c`, API `GET cuadro/201`).
