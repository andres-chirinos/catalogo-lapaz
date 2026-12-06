---
type: Dataset
title: PERSONAL QUE TRABAJA EN ESTACIONES INTEGRALES Y MÓDULOS POLICIALES SEGÚN MACRODISTRITO Y DISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PERSONAL QUE TRABAJA EN ESTACIONES INTEGRALES Y MÓDULOS
  POLICIALES SEGÚN MACRODISTRITO Y DISTRITO, 2010 - 2020 ((En número de efectivos policiales)). Fuente:
  Secretaría Municipal de Movilidad y Seguridad Ciudadana - Dirección de Seguridad Ciudadana - Unidad
  de Prevención Situacional.'
resource: /nodes/c456-personal-que-trabaja-en-estaciones-integrales-y-modulos-policiales-seg/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c456-personal-que-trabaja-en-estaciones-integrales-y-modulos-policiales-seg/datapackage.yaml
  title: Contrato Frictionless Data Package de PERSONAL QUE TRABAJA EN ESTACIONES INTEGRALES Y MÓDULOS
    POLICIALES SEGÚN MACRODISTRITO Y DISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=456&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=456
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c456-personal-que-trabaja-en-estaciones-integrales-y-modulos-policiales-seg/datapackage.yaml
    sha256: 3e915618627e47bb1c719edf036d3371ec1fb10e9bafb1b590b166a2ccafc6e7
  distributions:
  - path: /nodes/c456-personal-que-trabaja-en-estaciones-integrales-y-modulos-policiales-seg/data.csv
    sha256: b93402710948d9a437d0a60e949668585ca8491a4f6d5d87a72955cd4a760c4e
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2023-12-31'
---

# PERSONAL QUE TRABAJA EN ESTACIONES INTEGRALES Y MÓDULOS POLICIALES SEGÚN MACRODISTRITO Y DISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PERSONAL QUE TRABAJA EN ESTACIONES INTEGRALES Y MÓDULOS POLICIALES SEGÚN MACRODISTRITO Y DISTRITO, 2010 - 2020.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `456` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Movilidad y Seguridad Ciudadana - Dirección de Seguridad Ciudadana - Unidad de Prevención Situacional
- **Unidad de medida:** (En número de efectivos policiales)
- **Última actualización SIT:** `2026-09-21T19:25:27.686Z`
- **Registros extraídos:** 273 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c456-personal-que-trabaja-en-estaciones-integrales-y-modulos-policiales-seg/datapackage.yaml) y [`data.csv`](../nodes/c456-personal-que-trabaja-en-estaciones-integrales-y-modulos-policiales-seg/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: En la gestión 2021, no se disponía de información sobre el personal que trabajaba en las Estaciones Integrales y Módulos Policiales
- Nota 2: En la gestión 2024 y 2025, los datos no fueron proporcionados por el Comando Departamental de Policía La Paz, habiendo realizado notas oportunamente por la Dirección de Seguridad Ciudadana

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c456-personal-que-trabaja-en-estaciones-integrales-y-modulos-policiales-seg/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=456&o=c`, API `GET cuadro/456`).
