---
type: Dataset
title: LÍNEAS DE POBREZA Y POBREZA EXTREMA EN BOLIVIANOS POR PERSONA AL MES SEGÚN ÁREA
description: 'MUNICIPIO DE LA PAZ Y BOLIVIA: LÍNEAS DE POBREZA Y POBREZA EXTREMA EN BOLIVIANOS POR PERSONA
  AL MES, SEGÚN ÁREA, 2010 - 2021 (p) ((En Bs. por persona/mes)). Fuente: Instituto Nacional de Estadística-
  UDAPE en base a datos del INE (Encuesta de Presupuestos Familiares 1990, Encuesta de EVI-FIS 1997, Encuesta
  de Hogares Programa Medición de Condiciones de Vida). Encuesta de Presupuestos Familiares 2015-2016.'
resource: /nodes/c225-lineas-de-pobreza-y-pobreza-extrema-en-bolivianos-por-persona-al-mes-s/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c225-lineas-de-pobreza-y-pobreza-extrema-en-bolivianos-por-persona-al-mes-s/datapackage.yaml
  title: Contrato Frictionless Data Package de LÍNEAS DE POBREZA Y POBREZA EXTREMA EN BOLIVIANOS POR PERSONA
    AL MES SEGÚN ÁREA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=225&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=225
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c225-lineas-de-pobreza-y-pobreza-extrema-en-bolivianos-por-persona-al-mes-s/datapackage.yaml
    sha256: 1c6f6f92f36303f19ef12a69a65d36786b931295dd572c61b91f08ac00759fa5
  distributions:
  - path: /nodes/c225-lineas-de-pobreza-y-pobreza-extrema-en-bolivianos-por-persona-al-mes-s/data.csv
    sha256: 7330176a8bb8449b6d0a0f9cc494245b3adbabb34b3e6b7f8a877a4347b3470a
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# LÍNEAS DE POBREZA Y POBREZA EXTREMA EN BOLIVIANOS POR PERSONA AL MES SEGÚN ÁREA

MUNICIPIO DE LA PAZ Y BOLIVIA: LÍNEAS DE POBREZA Y POBREZA EXTREMA EN BOLIVIANOS POR PERSONA AL MES, SEGÚN ÁREA, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `225` (Capítulo 2: Información General)
- **Fuente institucional:** Instituto Nacional de Estadística- UDAPE en base a datos del INE (Encuesta de Presupuestos Familiares 1990, Encuesta de EVI-FIS 1997, Encuesta de Hogares Programa Medición de Condiciones de Vida). Encuesta de Presupuestos Familiares 2015-2016
- **Unidad de medida:** (En Bs. por persona/mes)
- **Última actualización SIT:** `2026-11-16T21:34:31.188Z`
- **Registros extraídos:** 96 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c225-lineas-de-pobreza-y-pobreza-extrema-en-bolivianos-por-persona-al-mes-s/datapackage.yaml) y [`data.csv`](../nodes/c225-lineas-de-pobreza-y-pobreza-extrema-en-bolivianos-por-persona-al-mes-s/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: El INE ha actualizado las líneas de pobreza con precios promedio e índice de no alimentos del IPC para las 9 ciudades capitales, la ciudad de El Alto, Resto Urbano para los años 2016 al 2019 (2016=100) y con base a valores unitarios de la sección de gastos alimentarios de la Encuesta de Hogares para la canasta rural
- Nota 2: La Metodología se Encuentra Disponible en: https://www.ine.gob.bo/index.php/estadisticas-economicas/actualizacion-lineas-de-pobreza/
- (1) No se dispone de las líneas de pobreza rural para 2010, dado que no se realizó la Encuesta de Hogares 2010
- (2) Las Encuestas de Hogares se realizaron en el periodo de Noviembre - Diciembre de cada gestión, excepto el año 2022 en el que se hicieron entre Octubre - Noviembre
- (3) INE en base a los datos de precios promedio al consumidor para las 9 ciudades capitales incluyendo la ciudad de El Alto para los años 2010 al 2014
- (4) Para los años 2016 al 2019, el dato para el área urbana corresponde al promedio ponderado del valor de las líneas
- UDAPE: Unidad de Análisis de Políticas Sociales y Económicas
- INE: Instituto Nacional de Estadísticas

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c225-lineas-de-pobreza-y-pobreza-extrema-en-bolivianos-por-persona-al-mes-s/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=225&o=c`, API `GET cuadro/225`).
