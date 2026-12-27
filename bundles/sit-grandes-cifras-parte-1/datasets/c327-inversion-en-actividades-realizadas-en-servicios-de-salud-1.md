---
type: Dataset
title: INVERSIÓN EN ACTIVIDADES REALIZADAS EN SERVICIOS DE SALUD (1)
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN EN ACTIVIDADES REALIZADAS EN SERVICIOS
  DE SALUD (1), 2010 - 2021 (p) ((En bolivianos)). Fuente: Secretaría Municipal de Planificación - Dirección
  de Investigación, Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal.'
resource: /nodes/c327-inversion-en-actividades-realizadas-en-servicios-de-salud-1/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c327-inversion-en-actividades-realizadas-en-servicios-de-salud-1/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN EN ACTIVIDADES REALIZADAS EN SERVICIOS DE SALUD
    (1)
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=327&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=327
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c327-inversion-en-actividades-realizadas-en-servicios-de-salud-1/datapackage.yaml
    sha256: ad5f0e98e51e075303cda55c0b06cc0d18d62b9dafef3cd738d03b3f9e2d91a8
  distributions:
  - path: /nodes/c327-inversion-en-actividades-realizadas-en-servicios-de-salud-1/data.csv
    sha256: 7deb4f501876b6de59a414fb2c116173aa72b4cfb5723906de3221386c8fec99
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INVERSIÓN EN ACTIVIDADES REALIZADAS EN SERVICIOS DE SALUD (1)

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN EN ACTIVIDADES REALIZADAS EN SERVICIOS DE SALUD (1), 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `327` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-11-12T22:37:54.785Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c327-inversion-en-actividades-realizadas-en-servicios-de-salud-1/datapackage.yaml) y [`data.csv`](../nodes/c327-inversion-en-actividades-realizadas-en-servicios-de-salud-1/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Los servicios de salud están compuestos por: equipamiento, servicios, SUMI, SSPAM, RED 118, Atención Integral de animales y consultorio móvil
- SUMI: Seguro Universal Materno Infantil
- SSPAM: Seguro de Salud Para el Adulto Mayor

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c327-inversion-en-actividades-realizadas-en-servicios-de-salud-1/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=327&o=c`, API `GET cuadro/327`).
