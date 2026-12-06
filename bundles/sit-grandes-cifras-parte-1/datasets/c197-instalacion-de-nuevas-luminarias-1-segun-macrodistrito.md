---
type: Dataset
title: INSTALACIÓN DE NUEVAS LUMINARIAS (1) SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INSTALACIÓN DE NUEVAS LUMINARIAS SEGÚN MACRODISTRITO,
  2010 - 2021 (p) ((En número de instalaciones)). Fuente: Secretaría Municipal de Infraestructura Pública
  - Dirección de Mantenimiento.'
resource: /nodes/c197-instalacion-de-nuevas-luminarias-1-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c197-instalacion-de-nuevas-luminarias-1-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de INSTALACIÓN DE NUEVAS LUMINARIAS (1) SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=197&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=197
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c197-instalacion-de-nuevas-luminarias-1-segun-macrodistrito/datapackage.yaml
    sha256: 1c099da4a06bba104351e18411a2008d24c582e080070c4420217f037fc1d91c
  distributions:
  - path: /nodes/c197-instalacion-de-nuevas-luminarias-1-segun-macrodistrito/data.csv
    sha256: 2267b5f7bb93887993587abc93f1660b822589623ead5d4636fd7a9e8e2ae68f
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INSTALACIÓN DE NUEVAS LUMINARIAS (1) SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INSTALACIÓN DE NUEVAS LUMINARIAS SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `197` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Infraestructura Pública - Dirección de Mantenimiento
- **Unidad de medida:** (En número de instalaciones)
- **Última actualización SIT:** `2026-10-29T19:40:23.580Z`
- **Registros extraídos:** 144 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c197-instalacion-de-nuevas-luminarias-1-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c197-instalacion-de-nuevas-luminarias-1-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Luminarias nuevas con salida de almacenes e instaladas en proyectos de ampliación, mejoramiento, mantenimiento correctivo y preventivo
- (2) El presupuesto de la gestión 2024 fue focalizado en la atención de emergencias, por tanto, se presenta una disminución en la instalación de nuevas luminarias

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c197-instalacion-de-nuevas-luminarias-1-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=197&o=c`, API `GET cuadro/197`).
