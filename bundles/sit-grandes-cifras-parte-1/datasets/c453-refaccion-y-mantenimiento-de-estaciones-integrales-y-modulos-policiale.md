---
type: Dataset
title: REFACCIÓN Y MANTENIMIENTO DE ESTACIONES INTEGRALES Y MÓDULOS POLICIALES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: REFACCIÓN Y MANTENIMIENTO DE ESTACIONES INTEGRALES
  Y MÓDULOS POLICIALES, 2010 - 2021 (p) ((En bolivianos)). Fuente: Secretaría Municipal de Movilidad y
  Seguridad Ciudadana - Dirección de Seguridad Ciudadana - Unidad de Prevención Situacional.'
resource: /nodes/c453-refaccion-y-mantenimiento-de-estaciones-integrales-y-modulos-policiale/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c453-refaccion-y-mantenimiento-de-estaciones-integrales-y-modulos-policiale/datapackage.yaml
  title: Contrato Frictionless Data Package de REFACCIÓN Y MANTENIMIENTO DE ESTACIONES INTEGRALES Y MÓDULOS
    POLICIALES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=453&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=453
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c453-refaccion-y-mantenimiento-de-estaciones-integrales-y-modulos-policiale/datapackage.yaml
    sha256: 45b516ce4804a09e22bd35d38a498b47c1a0cd152a0b7031d98786d239c5ce8f
  distributions:
  - path: /nodes/c453-refaccion-y-mantenimiento-de-estaciones-integrales-y-modulos-policiale/data.csv
    sha256: 9b06d1c9b0bb064014c48a0a499223b4499dc0f830342d833a81c1ef1ec24a40
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2021-12-31'
---

# REFACCIÓN Y MANTENIMIENTO DE ESTACIONES INTEGRALES Y MÓDULOS POLICIALES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: REFACCIÓN Y MANTENIMIENTO DE ESTACIONES INTEGRALES Y MÓDULOS POLICIALES, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `453` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Movilidad y Seguridad Ciudadana - Dirección de Seguridad Ciudadana - Unidad de Prevención Situacional
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-11-16T21:50:30.248Z`
- **Registros extraídos:** 49 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c453-refaccion-y-mantenimiento-de-estaciones-integrales-y-modulos-policiale/datapackage.yaml) y [`data.csv`](../nodes/c453-refaccion-y-mantenimiento-de-estaciones-integrales-y-modulos-policiale/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: La información fue extraída del Sistema de Gestión Pública (SIGEP)

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c453-refaccion-y-mantenimiento-de-estaciones-integrales-y-modulos-policiale/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=453&o=c`, API `GET cuadro/453`).
