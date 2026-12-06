---
type: Dataset
title: SOLICITUDES DE ALBERGUE (1) ATENDIDAS EN LA LÍNEA 156 SEGÚN INSTITUCIÓN SOLICITANTE
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: SOLICITUDES DE ALBERGUE (1) ATENDIDAS EN LA LÍNEA
  156 SEGÚN INSTITUCIÓN SOLICITANTE, 2010 - 2021 (p) ((En número)). Fuente: Secretaria Municipal de Desarrollo
  Humano -Dirección de Atención Social Integral -Unidad de Defensoría Municipal.'
resource: /nodes/c132-solicitudes-de-albergue-1-atendidas-en-la-linea-156-segun-institucion/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c132-solicitudes-de-albergue-1-atendidas-en-la-linea-156-segun-institucion/datapackage.yaml
  title: Contrato Frictionless Data Package de SOLICITUDES DE ALBERGUE (1) ATENDIDAS EN LA LÍNEA 156 SEGÚN
    INSTITUCIÓN SOLICITANTE
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=132&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=132
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c132-solicitudes-de-albergue-1-atendidas-en-la-linea-156-segun-institucion/datapackage.yaml
    sha256: 3bc96320d0365cfa8e395df710b9b92708f883061644c9a45d7d267640530c84
  distributions:
  - path: /nodes/c132-solicitudes-de-albergue-1-atendidas-en-la-linea-156-segun-institucion/data.csv
    sha256: d22aaf64c65446ce78ac5dcb31ce7ec057fa3960912c8c6754e1543e8ef2ae69
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# SOLICITUDES DE ALBERGUE (1) ATENDIDAS EN LA LÍNEA 156 SEGÚN INSTITUCIÓN SOLICITANTE

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: SOLICITUDES DE ALBERGUE (1) ATENDIDAS EN LA LÍNEA 156 SEGÚN INSTITUCIÓN SOLICITANTE, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `132` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral -Unidad de Defensoría Municipal
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-11-13T14:59:10.545Z`
- **Registros extraídos:** 182 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c132-solicitudes-de-albergue-1-atendidas-en-la-linea-156-segun-institucion/datapackage.yaml) y [`data.csv`](../nodes/c132-solicitudes-de-albergue-1-atendidas-en-la-linea-156-segun-institucion/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Por ser la línea de emergencia 156 no realiza ningún tipo de Albergue
- Nota 2: Para 2022 y 2023 la línea 156 no atendió solicitudes de albergue
- (1) Administrado por el personal de la Línea 156, es el lugar donde se cobija a niños y niñas rescatados para brindarles protección y prevención
- SLIM: Servicio Legal Integral Municipal
- DNA: Defensoría de la Niñez y Adolescencia
- PAC: Patrulla de Auxilio Ciudadano

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c132-solicitudes-de-albergue-1-atendidas-en-la-linea-156-segun-institucion/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=132&o=c`, API `GET cuadro/132`).
