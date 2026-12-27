---
type: Dataset
title: REFACCIÓN Y MANTENIMIENTO DE ESTACIONES INTEGRALES Y MÓDULOS POLICIALES POR MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: REFACCIÓN Y MANTENIMIENTO DE ESTACIONES INTEGRALES
  Y MÓDULOS POLICIALES POR MACRODISTRITO, 2010 - 2021 (p) ((En número de edificaciones)). Fuente: Secretaría
  Municipal de Movilidad y Seguridad Ciudadana - Dirección de Seguridad Ciudadana.'
resource: /nodes/c452-refaccion-y-mantenimiento-de-estaciones-integrales-y-modulos-policiale/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c452-refaccion-y-mantenimiento-de-estaciones-integrales-y-modulos-policiale/datapackage.yaml
  title: Contrato Frictionless Data Package de REFACCIÓN Y MANTENIMIENTO DE ESTACIONES INTEGRALES Y MÓDULOS
    POLICIALES POR MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=452&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=452
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c452-refaccion-y-mantenimiento-de-estaciones-integrales-y-modulos-policiale/datapackage.yaml
    sha256: 2961fd7fdae1fb4d19ee4fe0253dcfeea41e926879c42adfe40b91d55b068ea8
  distributions:
  - path: /nodes/c452-refaccion-y-mantenimiento-de-estaciones-integrales-y-modulos-policiale/data.csv
    sha256: 48527449e42b8b8b923aaa81c7b843f31cd305a5d8e701f70fa9e87ce0be2a1f
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# REFACCIÓN Y MANTENIMIENTO DE ESTACIONES INTEGRALES Y MÓDULOS POLICIALES POR MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: REFACCIÓN Y MANTENIMIENTO DE ESTACIONES INTEGRALES Y MÓDULOS POLICIALES POR MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `452` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Movilidad y Seguridad Ciudadana - Dirección de Seguridad Ciudadana
- **Unidad de medida:** (En número de edificaciones)
- **Última actualización SIT:** `2026-04-15T13:00:55.115Z`
- **Registros extraídos:** 128 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c452-refaccion-y-mantenimiento-de-estaciones-integrales-y-modulos-policiale/datapackage.yaml) y [`data.csv`](../nodes/c452-refaccion-y-mantenimiento-de-estaciones-integrales-y-modulos-policiale/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) En la gestión 2020, de las 102 infraestructuras policiales entre E.P.I.s y Módulos Policiales, en total se realizaron 65 intervenciones entre trabajos preventivos (trabajos programados) y correctivos (trabajos de emergencia). Asi también se realizó el mantenimiento del Centro de Monitoreo, a la Estación de Bomberos Antofagasta y a los 2 Centros Penitenciarios Femeninos del municipio con trabajos preventivos

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c452-refaccion-y-mantenimiento-de-estaciones-integrales-y-modulos-policiale/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=452&o=c`, API `GET cuadro/452`).
