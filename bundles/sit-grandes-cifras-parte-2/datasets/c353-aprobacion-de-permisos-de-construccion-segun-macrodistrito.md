---
type: Dataset
title: APROBACIÓN DE PERMISOS DE CONSTRUCCIÓN SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: APROBACIÓN DE PERMISOS DE CONSTRUCCIÓN SEGÚN MACRODISTRITO,
  2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Planificación - Dirección de Desarrollo
  y Administración Territorial.'
resource: /nodes/c353-aprobacion-de-permisos-de-construccion-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c353-aprobacion-de-permisos-de-construccion-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de APROBACIÓN DE PERMISOS DE CONSTRUCCIÓN SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=353&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=353
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c353-aprobacion-de-permisos-de-construccion-segun-macrodistrito/datapackage.yaml
    sha256: da08d567eb15a3995cbbe10140e295fd2de6e295003f67c345cabb055685d623
  distributions:
  - path: /nodes/c353-aprobacion-de-permisos-de-construccion-segun-macrodistrito/data.csv
    sha256: b6a7c2c4fd7bbd07df1ee21a4e3b6142715742dd156c46b086a3fe5a6b86d83f
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# APROBACIÓN DE PERMISOS DE CONSTRUCCIÓN SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: APROBACIÓN DE PERMISOS DE CONSTRUCCIÓN SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `353` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Desarrollo y Administración Territorial
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-04-06T14:23:00.246Z`
- **Registros extraídos:** 112 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c353-aprobacion-de-permisos-de-construccion-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c353-aprobacion-de-permisos-de-construccion-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) A partir de la gestión 2013 se implementa el nuevo "Proceso de Otorgación de Permisos de Construcción" que sustituye a la modalidad de "Aprobación de Planos". La información es obtenida del Sistema Municipal de Gestión de Procesos SIMGEP
- (2) A partir del mes de noviembre de la gestión 2017 se implementa el nuevo servicio de "Otorgación de Permisos de Construcción en Línea". La información es obtenida del Sistema de Información Territorial versión 3 (SIT v3)

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c353-aprobacion-de-permisos-de-construccion-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=353&o=c`, API `GET cuadro/353`).
