---
type: Dataset
title: ESTADO DE AVANCE DE BARRIOS DE MIL COLORES, SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ESTADO DE AVANCE DE BARRIOS DE VERDAD Y DE MIL COLORES
  SEGÚN MACRODISTRITO Y ESTADO DE AVANCE, 2006 - 2021 (p) ((En número de barrios)). Fuente: Secretaría
  Municipal de Infraestructura Pública.'
resource: /nodes/c183-estado-de-avance-de-barrios-de-mil-colores-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c183-estado-de-avance-de-barrios-de-mil-colores-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de ESTADO DE AVANCE DE BARRIOS DE MIL COLORES, SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=183&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=183
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c183-estado-de-avance-de-barrios-de-mil-colores-segun-macrodistrito/datapackage.yaml
    sha256: 8f79c476f2aff089999d26395cbcb9b40564d074276a2809ff52b41b2d77fb1a
  distributions:
  - path: /nodes/c183-estado-de-avance-de-barrios-de-mil-colores-segun-macrodistrito/data.csv
    sha256: b9de7ec740afb97f0d296781947261e149ed7315e28bb9cc924a5276f0f73074
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2006-01-01'
      end: '2025-12-31'
---

# ESTADO DE AVANCE DE BARRIOS DE MIL COLORES, SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ESTADO DE AVANCE DE BARRIOS DE VERDAD Y DE MIL COLORES SEGÚN MACRODISTRITO Y ESTADO DE AVANCE, 2006 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `183` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Infraestructura Pública
- **Unidad de medida:** (En número de barrios)
- **Última actualización SIT:** `2026-10-30T13:19:33.529Z`
- **Registros extraídos:** 140 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c183-estado-de-avance-de-barrios-de-mil-colores-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c183-estado-de-avance-de-barrios-de-mil-colores-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: A partir de la gestión 2025 la Agencia por el Bien Común se incorpora a la estructura organizacional de la Secretaría Municipal de Infraestructura Pública, integrándose sus funciones a las competencias de dicha Secretaría

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c183-estado-de-avance-de-barrios-de-mil-colores-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=183&o=c`, API `GET cuadro/183`).
