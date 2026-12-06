---
type: Dataset
title: CONCENTRACIÓN, EN PROMEDIO POR AÑO, DE DIÓXIDO DE NITRÓGENO (NO2) SEGÚN ESTACIÓN DE MONITOREO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CONCENTRACIÓN, EN PROMEDIO POR AÑO, DE DIÓXIDO DE
  NITRÓGENO (NO2) SEGÚN ESTACIÓN DE MONITOREO, 2010 - 2021 (p) ((En µgNO2/m3)). Fuente: Autoridad Ambiental
  Municipal.'
resource: /nodes/c492-concentracion-en-promedio-por-ano-de-dioxido-de-nitrogeno-no2-segun-es/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c492-concentracion-en-promedio-por-ano-de-dioxido-de-nitrogeno-no2-segun-es/datapackage.yaml
  title: Contrato Frictionless Data Package de CONCENTRACIÓN, EN PROMEDIO POR AÑO, DE DIÓXIDO DE NITRÓGENO
    (NO2) SEGÚN ESTACIÓN DE MONITOREO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=492&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=492
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c492-concentracion-en-promedio-por-ano-de-dioxido-de-nitrogeno-no2-segun-es/datapackage.yaml
    sha256: b20388dceaad50f02618f2e0adee6dfb53d6fee62b52715c9e4650681f9bd64e
  distributions:
  - path: /nodes/c492-concentracion-en-promedio-por-ano-de-dioxido-de-nitrogeno-no2-segun-es/data.csv
    sha256: f152039fdd5513ad2a573857f897881fcd5e691d7dfeb3a1e8ec377f37891626
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CONCENTRACIÓN, EN PROMEDIO POR AÑO, DE DIÓXIDO DE NITRÓGENO (NO2) SEGÚN ESTACIÓN DE MONITOREO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CONCENTRACIÓN, EN PROMEDIO POR AÑO, DE DIÓXIDO DE NITRÓGENO (NO2) SEGÚN ESTACIÓN DE MONITOREO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `492` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Autoridad Ambiental Municipal
- **Unidad de medida:** (En µgNO2/m3)
- **Última actualización SIT:** `2026-04-15T13:44:48.841Z`
- **Registros extraídos:** 240 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c492-concentracion-en-promedio-por-ano-de-dioxido-de-nitrogeno-no2-segun-es/datapackage.yaml) y [`data.csv`](../nodes/c492-concentracion-en-promedio-por-ano-de-dioxido-de-nitrogeno-no2-segun-es/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: El valor guía anual es 40 microgramos/metro cúbico, es el límite permisible según el reglamento de Gestión Ambiental del Municipio de La Paz; Límites máximos permisibles para la emisión de gases y partículas - Guías de calidad del aire de la OMS - Actualización mundial 2005 y la Norma Boliviana 62011:2008 Calidad del aire - Contaminantes criterio exterior - Límites máximos permisibles
- Nota 2: La estación de la Terminal se instaló a partir de una solicitud de la junta de vecinos de Challapampa, iniciándose los monitoreos en la segunda quincena de mayo del año 2012
- n.d.: No disponible
- OMS: Organización Mundial de la Salud
- µgNO2/m3: Microgramos de dióxido de nitrógeno por metro cúbico de aire ambiente

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c492-concentracion-en-promedio-por-ano-de-dioxido-de-nitrogeno-no2-segun-es/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=492&o=c`, API `GET cuadro/492`).
