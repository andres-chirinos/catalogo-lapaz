---
type: Dataset
title: PROGRAMA DE INFRAESTRUCTURA RESILIENTE OBRAS DE CANALIZACIÓN Y EMBOVEDADOS SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PROGRAMA DE DRENAJE PLUVIAL OBRAS DE CANALIZACIÓN
  Y EMBOVEDADOS SEGÚN MACRODISTRITO, 2011 - 2021 (p) ((En metros lineales)). Fuente: Secretaría Municipal
  de Resiliencia y Gestión de Vulnerabilidades - Programa de Infraestructura Resiliente.'
resource: /nodes/c586-programa-de-infraestructura-resiliente-obras-de-canalizacion-y-emboved/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c586-programa-de-infraestructura-resiliente-obras-de-canalizacion-y-emboved/datapackage.yaml
  title: Contrato Frictionless Data Package de PROGRAMA DE INFRAESTRUCTURA RESILIENTE OBRAS DE CANALIZACIÓN
    Y EMBOVEDADOS SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=586&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=586
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c586-programa-de-infraestructura-resiliente-obras-de-canalizacion-y-emboved/datapackage.yaml
    sha256: 365692ab5fc5a50e3877968192381c19961e22081baa2b1fb4221b985e8b829d
  distributions:
  - path: /nodes/c586-programa-de-infraestructura-resiliente-obras-de-canalizacion-y-emboved/data.csv
    sha256: c425b6c2f891610ab051ce0bdbba4fdc2150998bb7db4d3f95f2d585d5ae8f78
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2011-01-01'
      end: '2025-12-31'
---

# PROGRAMA DE INFRAESTRUCTURA RESILIENTE OBRAS DE CANALIZACIÓN Y EMBOVEDADOS SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PROGRAMA DE DRENAJE PLUVIAL OBRAS DE CANALIZACIÓN Y EMBOVEDADOS SEGÚN MACRODISTRITO, 2011 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `586` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Resiliencia y Gestión de Vulnerabilidades - Programa de Infraestructura Resiliente
- **Unidad de medida:** (En metros lineales)
- **Última actualización SIT:** `2026-04-23T19:15:47.362Z`
- **Registros extraídos:** 78 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c586-programa-de-infraestructura-resiliente-obras-de-canalizacion-y-emboved/datapackage.yaml) y [`data.csv`](../nodes/c586-programa-de-infraestructura-resiliente-obras-de-canalizacion-y-emboved/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: El reporte hasta el segundo semestre de la gestión 2022 con una obra de impacto a cargo del Programa de Infraestructura Resiliente (antes Programa de Drenaje Pluvial), Macrodistrito Centro " Const. Embovedado Río Choqueyapu Aguas Abajo Gruta de Lourdes”. Se encuentra concluido y con acta de recepción definitiva con un avance del 100%
- Nota 2: A partir de la gestión 2023, se modifica el nombre del Programa de Drenaje Pluvial a Programa de Infraestructura Resiliente
- Nota 3: El reporte de la gestión 2023 con obras de impacto a cargo del Programa de Infraestructura Resiliente, son iniciados y con recepción definitiva
- Nota 4: Se consideran los proyectos que cuentan con recepción definitiva, provisional e inicio de obra
- Nota 5: Se aclara que en algunos casos la obra de canalización es límite entre dos macro distritos, por tanto, los metros lineales ejecutados se dividen entre ambos macro distritos y se muestran de esa manera en la tabla

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c586-programa-de-infraestructura-resiliente-obras-de-canalizacion-y-emboved/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=586&o=c`, API `GET cuadro/586`).
