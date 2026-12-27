---
type: Dataset
title: ESTACIONES INTEGRALES Y MÓDULOS POLICIALES CONSTRUIDOS Y AMPLIADOS POR MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ESTACIONES INTEGRALES Y MÓDULOS POLICIALES CONSTRUIDOS
  Y AMPLIADOS POR MACRODISTRITO, 2010 - 2021 (p) ((En número de edificaciones)). Fuente: Secretaría Municipal
  de Movilidad y Seguridad Ciudadana - Dirección de Seguridad Ciudadana - Unidad Prevención Situacional.'
resource: /nodes/c451-estaciones-integrales-y-modulos-policiales-construidos-y-ampliados-por/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c451-estaciones-integrales-y-modulos-policiales-construidos-y-ampliados-por/datapackage.yaml
  title: Contrato Frictionless Data Package de ESTACIONES INTEGRALES Y MÓDULOS POLICIALES CONSTRUIDOS
    Y AMPLIADOS POR MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=451&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=451
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c451-estaciones-integrales-y-modulos-policiales-construidos-y-ampliados-por/datapackage.yaml
    sha256: 8b57ce9d22a48263e761550a31f1611c6ba57ea7d075a6e9af61468cc928f861
  distributions:
  - path: /nodes/c451-estaciones-integrales-y-modulos-policiales-construidos-y-ampliados-por/data.csv
    sha256: f29430df8a2a9743813dfdd7fb5cd9f9d6e47f0c4fde6bbbf5ba99752da99352
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# ESTACIONES INTEGRALES Y MÓDULOS POLICIALES CONSTRUIDOS Y AMPLIADOS POR MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ESTACIONES INTEGRALES Y MÓDULOS POLICIALES CONSTRUIDOS Y AMPLIADOS POR MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `451` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Movilidad y Seguridad Ciudadana - Dirección de Seguridad Ciudadana - Unidad Prevención Situacional
- **Unidad de medida:** (En número de edificaciones)
- **Última actualización SIT:** `2026-05-19T20:48:40.835Z`
- **Registros extraídos:** 144 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c451-estaciones-integrales-y-modulos-policiales-construidos-y-ampliados-por/datapackage.yaml) y [`data.csv`](../nodes/c451-estaciones-integrales-y-modulos-policiales-construidos-y-ampliados-por/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) En la gestión 2020 se realizaron mantenimientos a Estaciones Policiales Integrales y Módulos Policiales. La Subalcaldía Maximiliano Paredes construyó el Módulo Policial Callampaya
- (2) En la gestión 2021 se realizó la entrega del Módulo Policial San Martín
- (3) En las gestiones 2022 y 2023 no se ejecutaron obras de construcción o ampliación de infraestructuras policiales
- (4) En las gestiones 2024 y 2025 no se realizó inscripciones de recursos para ampliaciones o nuevos equipamientos policiales

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c451-estaciones-integrales-y-modulos-policiales-construidos-y-ampliados-por/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=451&o=c`, API `GET cuadro/451`).
