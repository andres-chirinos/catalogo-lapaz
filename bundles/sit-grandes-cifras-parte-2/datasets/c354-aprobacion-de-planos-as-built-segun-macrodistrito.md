---
type: Dataset
title: APROBACIÓN DE PLANOS AS BUILT SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: APROBACIÓN DE PLANOS AS BUILT SEGÚN MACRODISTRITO,
  2013 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Planificación - Dirección de Desarrollo
  y Administración Territorial.'
resource: /nodes/c354-aprobacion-de-planos-as-built-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c354-aprobacion-de-planos-as-built-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de APROBACIÓN DE PLANOS AS BUILT SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=354&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=354
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c354-aprobacion-de-planos-as-built-segun-macrodistrito/datapackage.yaml
    sha256: 64bb92bb4bc45c253edef1008c48908f32115b36f4b01f2d197bdeac59456013
  distributions:
  - path: /nodes/c354-aprobacion-de-planos-as-built-segun-macrodistrito/data.csv
    sha256: 71b19d7ebc6abd62866842e7e3c0bb05cfae223abdf666269159501c94232bd6
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2013-01-01'
      end: '2025-12-31'
---

# APROBACIÓN DE PLANOS AS BUILT SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: APROBACIÓN DE PLANOS AS BUILT SEGÚN MACRODISTRITO, 2013 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `354` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Desarrollo y Administración Territorial
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-04-06T14:27:30.946Z`
- **Registros extraídos:** 91 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c354-aprobacion-de-planos-as-built-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c354-aprobacion-de-planos-as-built-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: La información es obtenida del Sistema Municipal de Gestión de Procesos S.I.M.GE.P.4
- Nota 2: Los Servicios Integrados de Administración Territorial y el Módulo de Trámites Territoriales como parte del Sistema de Información Territorial SITv3 se aprobaron mediante Resolución Administrativa Nº 015/2018 de la Secretaría Municipal de Planificación para el Desarrollo en fecha 05 de noviembre de 2018
- (1) A partir de la gestión 2013 se implementa el nuevo "Proceso de Aprobación de Planos As Built" como la aprobación de planos definitiva de edificaciones ya construidas
- (2) La gestión 2021 considera los planos as built aprobados en el marco de los combos territoriales (As Built + Certificación, Fraccionamiento en propiedad horizontal + Certificación y As Built + Fraccionamiento en propiedad horizontal + Certificación)

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c354-aprobacion-de-planos-as-built-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=354&o=c`, API `GET cuadro/354`).
