---
type: Dataset
title: DÉFICIT DE AULAS (1) SEGÚN MACRODISTRITO Y DEPENDENCIA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: DÉFICIT DE AULAS (1) SEGÚN MACRODISTRITO Y DEPENDENCIA,
  2010 - 2022 (p) ((En número de aulas)). Fuente: Secretaría Municipal de Planificación - Dirección de
  Investigación, Información y Estadísticas Municipales.'
resource: /nodes/c591-deficit-de-aulas-1-segun-macrodistrito-y-dependencia/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c591-deficit-de-aulas-1-segun-macrodistrito-y-dependencia/datapackage.yaml
  title: Contrato Frictionless Data Package de DÉFICIT DE AULAS (1) SEGÚN MACRODISTRITO Y DEPENDENCIA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=591&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=591
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c591-deficit-de-aulas-1-segun-macrodistrito-y-dependencia/datapackage.yaml
    sha256: 4d8a8d32b9449d2217dd18b8c83fcc820cbdcc1fa9f46ed111eddfa43ce8bf4f
  distributions:
  - path: /nodes/c591-deficit-de-aulas-1-segun-macrodistrito-y-dependencia/data.csv
    sha256: d2ad2389288f57aec9874daa5fa455d49575b1500c74707fe31613ee1a41f788
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2024-12-31'
---

# DÉFICIT DE AULAS (1) SEGÚN MACRODISTRITO Y DEPENDENCIA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: DÉFICIT DE AULAS (1) SEGÚN MACRODISTRITO Y DEPENDENCIA, 2010 - 2022 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `591` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales
- **Unidad de medida:** (En número de aulas)
- **Última actualización SIT:** `2025-08-12T21:02:47.386Z`
- **Registros extraídos:** 98 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c591-deficit-de-aulas-1-segun-macrodistrito-y-dependencia/datapackage.yaml) y [`data.csv`](../nodes/c591-deficit-de-aulas-1-segun-macrodistrito-y-dependencia/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Este cuadro fue elaborado con la base de la UNACE
- Nota 2: Debido a la pandemia COVID-19 no se calculó este indicador para la gestión 2020
- UNACE: Unidad de Alimentación Complementaria Escolar
- (1) El Déficit/Superávit de Aulas representa la diferencia entre aulas requeridas menos las aulas disponibles. Para el número de aulas requeridas se consideró como óptimo 35 estudiantes por aula

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c591-deficit-de-aulas-1-segun-macrodistrito-y-dependencia/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=591&o=c`, API `GET cuadro/591`).
