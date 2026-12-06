---
type: Dataset
title: CONCENTRACIÓN DE OZONO TROPOSFÉRICO (O3) EN PROMEDIO ANUAL SEGÚN ESTACIÓN DE MONITOREO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CONCENTRACIÓN DE OZONO TROPOSFÉRICO (O3) EN PROMEDIO
  ANUAL SEGÚN ESTACIÓN DE MONITOREO, 2010 - 2021 (p) ((En μgO3/m3)). Fuente: Autoridad Ambiental Municipal.'
resource: /nodes/c491-concentracion-de-ozono-troposferico-o3-en-promedio-anual-segun-estacio/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c491-concentracion-de-ozono-troposferico-o3-en-promedio-anual-segun-estacio/datapackage.yaml
  title: Contrato Frictionless Data Package de CONCENTRACIÓN DE OZONO TROPOSFÉRICO (O3) EN PROMEDIO ANUAL
    SEGÚN ESTACIÓN DE MONITOREO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=491&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=491
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c491-concentracion-de-ozono-troposferico-o3-en-promedio-anual-segun-estacio/datapackage.yaml
    sha256: 6e2235382c50e13fe3be3045a3b36cc70bc4c62d5509e7348afa0f5c496b6aac
  distributions:
  - path: /nodes/c491-concentracion-de-ozono-troposferico-o3-en-promedio-anual-segun-estacio/data.csv
    sha256: e9d2207139f4e73f32e1dd281955ab212e5150c166fda828ebcd3f717f5c1290
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CONCENTRACIÓN DE OZONO TROPOSFÉRICO (O3) EN PROMEDIO ANUAL SEGÚN ESTACIÓN DE MONITOREO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CONCENTRACIÓN DE OZONO TROPOSFÉRICO (O3) EN PROMEDIO ANUAL SEGÚN ESTACIÓN DE MONITOREO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `491` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Autoridad Ambiental Municipal
- **Unidad de medida:** (En μgO3/m3)
- **Última actualización SIT:** `2026-04-15T13:43:08.077Z`
- **Registros extraídos:** 240 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c491-concentracion-de-ozono-troposferico-o3-en-promedio-anual-segun-estacio/datapackage.yaml) y [`data.csv`](../nodes/c491-concentracion-de-ozono-troposferico-o3-en-promedio-anual-segun-estacio/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: El valor guía anual, 60 microgramos/metro cúbico, es el límite permisible según el reglamento de Gestión Ambiental del Municipio de La Paz y la Norma Boliviana 62011:2008 Calidad del aire - Contaminantes criterio exterior - Límites máximos permisibles
- Nota 2: A partir del año 2006 los registros de la estación de San Antonio fueron descontinuados debido a la existencia de datos similares en estaciones próximas, no obstante en la gestión 2017 se retomaron los monitoreos en San Antonio. El año 2007 se iniciaron las mediciones en el Garaje Municipal. La estación de la terminal se instaló a partir de una solicitud de la junta de vecinos de Challapampa, iniciándose los monitoreos en la segunda quincena de mayo del año 2012
- µgO3/m3: Microgramos de ozono troposférico por metro cúbico de aire ambiente
- n.d.: No disponible

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c491-concentracion-de-ozono-troposferico-o3-en-promedio-anual-segun-estacio/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=491&o=c`, API `GET cuadro/491`).
