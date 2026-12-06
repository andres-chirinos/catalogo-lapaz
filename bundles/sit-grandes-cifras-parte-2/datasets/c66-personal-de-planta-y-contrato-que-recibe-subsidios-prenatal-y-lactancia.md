---
type: Dataset
title: PERSONAL DE PLANTA Y CONTRATO QUE RECIBE SUBSIDIOS PRENATAL Y LACTANCIA SEGÚN SEXO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PERSONAL DE PLANTA Y CONTRATO QUE RECIBE SUBSIDIOS
  PRENATAL Y LACTANCIA SEGÚN SEXO, 2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Administración
  y Finanzas - Dirección de Gestión de Recursos Humanos.'
resource: /nodes/c66-personal-de-planta-y-contrato-que-recibe-subsidios-prenatal-y-lactancia/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c66-personal-de-planta-y-contrato-que-recibe-subsidios-prenatal-y-lactancia/datapackage.yaml
  title: Contrato Frictionless Data Package de PERSONAL DE PLANTA Y CONTRATO QUE RECIBE SUBSIDIOS PRENATAL
    Y LACTANCIA SEGÚN SEXO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=66&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=66
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c66-personal-de-planta-y-contrato-que-recibe-subsidios-prenatal-y-lactancia/datapackage.yaml
    sha256: 8ffa131810114cf6a5c58b084947fa606975d1b3e7af8f5387766e137bbac846
  distributions:
  - path: /nodes/c66-personal-de-planta-y-contrato-que-recibe-subsidios-prenatal-y-lactancia/data.csv
    sha256: 652cea68180319e1b313e0257d40e8a10bab84ad95b0b1a428f09a525190a5dd
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PERSONAL DE PLANTA Y CONTRATO QUE RECIBE SUBSIDIOS PRENATAL Y LACTANCIA SEGÚN SEXO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PERSONAL DE PLANTA Y CONTRATO QUE RECIBE SUBSIDIOS PRENATAL Y LACTANCIA SEGÚN SEXO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `66` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Administración y Finanzas - Dirección de Gestión de Recursos Humanos
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-10-21T23:30:47.312Z`
- **Registros extraídos:** 144 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c66-personal-de-planta-y-contrato-que-recibe-subsidios-prenatal-y-lactancia/datapackage.yaml) y [`data.csv`](../nodes/c66-personal-de-planta-y-contrato-que-recibe-subsidios-prenatal-y-lactancia/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c66-personal-de-planta-y-contrato-que-recibe-subsidios-prenatal-y-lactancia/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=66&o=c`, API `GET cuadro/66`).
