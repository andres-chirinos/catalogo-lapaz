---
type: Dataset
title: POBLACIÓN QUE INGRESÓ AL ALBERGUE INTEGRAL PARA MUJERES VÍCTIMAS DE VIOLENCIA Y SUS DEPENDIENTES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: POBLACIÓN QUE INGRESÓ AL ALBERGUE INTEGRAL PARA MUJERES
  VÍCTIMAS DE VIOLENCIA Y SUS DEPENDIENTES (1) 2015 - 2021 (p) ((En número)). Fuente: Secretaria Municipal
  de Desarrollo Humano -Dirección de Atención Social Integral -Unidad de Defensoría Municipal.'
resource: /nodes/c93-poblacion-que-ingreso-al-albergue-integral-para-mujeres-victimas-de-vio/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c93-poblacion-que-ingreso-al-albergue-integral-para-mujeres-victimas-de-vio/datapackage.yaml
  title: Contrato Frictionless Data Package de POBLACIÓN QUE INGRESÓ AL ALBERGUE INTEGRAL PARA MUJERES
    VÍCTIMAS DE VIOLENCIA Y SUS DEPENDIENTES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=93&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=93
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c93-poblacion-que-ingreso-al-albergue-integral-para-mujeres-victimas-de-vio/datapackage.yaml
    sha256: 67b0787c1a4ff7e88e824c5a93ad7777b8b013260290dba24701587a160a0f46
  distributions:
  - path: /nodes/c93-poblacion-que-ingreso-al-albergue-integral-para-mujeres-victimas-de-vio/data.csv
    sha256: 4dbc556771549c2ea93eb65f34442299c9f1bc055e20c2908dbeb23ac2b1cec3
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2015-01-01'
      end: '2025-12-31'
---

# POBLACIÓN QUE INGRESÓ AL ALBERGUE INTEGRAL PARA MUJERES VÍCTIMAS DE VIOLENCIA Y SUS DEPENDIENTES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: POBLACIÓN QUE INGRESÓ AL ALBERGUE INTEGRAL PARA MUJERES VÍCTIMAS DE VIOLENCIA Y SUS DEPENDIENTES (1) 2015 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `93` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral -Unidad de Defensoría Municipal
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-10T15:20:25.081Z`
- **Registros extraídos:** 60 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c93-poblacion-que-ingreso-al-albergue-integral-para-mujeres-victimas-de-vio/datapackage.yaml) y [`data.csv`](../nodes/c93-poblacion-que-ingreso-al-albergue-integral-para-mujeres-victimas-de-vio/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: El Albergue Integral Para Mujeres Victimas de Violencia y sus Dependientes inicio sus funciones a partir del 25 de noviembre de 2015
- Nota 2: El "Albergue Integral para mujeres víctimas de violencia y sus dependientes", brinda acogida temporal y oportuna a mujeres y sus dependientes que se encuentran en situación de violencia, promoviendo espacios de empoderamiento

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c93-poblacion-que-ingreso-al-albergue-integral-para-mujeres-victimas-de-vio/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=93&o=c`, API `GET cuadro/93`).
