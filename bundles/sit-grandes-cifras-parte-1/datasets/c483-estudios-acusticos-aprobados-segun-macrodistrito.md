---
type: Dataset
title: ESTUDIOS ACÚSTICOS APROBADOS SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ESTUDIOS ACÚSTICOS APROBADOS SEGÚN MACRODISTRITO,
  2010 - 2021 (p) ((En número de estudios)). Fuente: Autoridad Ambiental Municipal.'
resource: /nodes/c483-estudios-acusticos-aprobados-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c483-estudios-acusticos-aprobados-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de ESTUDIOS ACÚSTICOS APROBADOS SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=483&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=483
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c483-estudios-acusticos-aprobados-segun-macrodistrito/datapackage.yaml
    sha256: 75459d149f49f305f588ebbaf1ac8e8f5def2747ed1228ae823e4155c1e61c75
  distributions:
  - path: /nodes/c483-estudios-acusticos-aprobados-segun-macrodistrito/data.csv
    sha256: 03bad359ca317233e88d777d6039d176f65abb16fda3ccc18a7ad8825ef393d9
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# ESTUDIOS ACÚSTICOS APROBADOS SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ESTUDIOS ACÚSTICOS APROBADOS SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `483` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Autoridad Ambiental Municipal
- **Unidad de medida:** (En número de estudios)
- **Última actualización SIT:** `2026-09-11T22:26:45.803Z`
- **Registros extraídos:** 112 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c483-estudios-acusticos-aprobados-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c483-estudios-acusticos-aprobados-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: No se han presentado estudios acústicos de actividades, obras o proyectos implementados en el Macrodistrito Zongo y Hampaturi
- Nota 2: El estudio Acústico es un documento de regulación de alcance particular, con carácter de declaración jurada que debe ser presentado por los representantes legales de las actividades de alto impacto sonoro para acceder a la Certificación Acústica

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c483-estudios-acusticos-aprobados-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=483&o=c`, API `GET cuadro/483`).
