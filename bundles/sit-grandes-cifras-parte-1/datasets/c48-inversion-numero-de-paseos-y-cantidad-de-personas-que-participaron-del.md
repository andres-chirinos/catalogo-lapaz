---
type: Dataset
title: INVERSIÓN, NÚMERO DE PASEOS Y CANTIDAD DE PERSONAS QUE PARTICIPARON DEL SERVICIO DEL BUS TURÍSTICO
  GRATUITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN, NÚMERO DE PASEOS Y CANTIDAD DE PERSONAS
  QUE PARTICIPARON DEL SERVICIO DEL BUS TURÍSTICO GRATUITO, 2010 - 2021 (p) ((En número y bolivianos)).
  Fuente: Secretaria Ejecutiva Municipal- Dirección de Actividades Económicas, Promoción de Inversiones
  y Turismo.'
resource: /nodes/c48-inversion-numero-de-paseos-y-cantidad-de-personas-que-participaron-del/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c48-inversion-numero-de-paseos-y-cantidad-de-personas-que-participaron-del/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN, NÚMERO DE PASEOS Y CANTIDAD DE PERSONAS QUE
    PARTICIPARON DEL SERVICIO DEL BUS TURÍSTICO GRATUITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=48&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=48
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c48-inversion-numero-de-paseos-y-cantidad-de-personas-que-participaron-del/datapackage.yaml
    sha256: 45721809a2cca36b4afde5158eb333687ce65dda1f54b43b97acf6a9ddba0edd
  distributions:
  - path: /nodes/c48-inversion-numero-de-paseos-y-cantidad-de-personas-que-participaron-del/data.csv
    sha256: 91837cdbebb42938485d7cad936aa6db1eda94e7428f89e9a380e54dddfe7373
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INVERSIÓN, NÚMERO DE PASEOS Y CANTIDAD DE PERSONAS QUE PARTICIPARON DEL SERVICIO DEL BUS TURÍSTICO GRATUITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN, NÚMERO DE PASEOS Y CANTIDAD DE PERSONAS QUE PARTICIPARON DEL SERVICIO DEL BUS TURÍSTICO GRATUITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `48` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Ejecutiva Municipal- Dirección de Actividades Económicas, Promoción de Inversiones y Turismo
- **Unidad de medida:** (En número y bolivianos)
- **Última actualización SIT:** `2026-11-10T22:03:46.359Z`
- **Registros extraídos:** 48 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c48-inversion-numero-de-paseos-y-cantidad-de-personas-que-participaron-del/datapackage.yaml) y [`data.csv`](../nodes/c48-inversion-numero-de-paseos-y-cantidad-de-personas-que-participaron-del/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: En la gestión 2020, por efectos sanitario COVID-19, no se realizó ningún paseo turístico
- Nota 2. Desde la gestión 2022 la Agencia para el Desarrollo Turístico La Paz Maravillosa pasó a ser la Unidad de Turismo dependiente de la Dirección de Turismo y Espacios Culturales de la Secretaría Municipal de Culturas y Turismo, en ese sentido, se desestimó la existencia del “bus turístico gratuito” y la mayoría de los recorridos se realizaron con invitados especiales, delegaciones de visitantes, personalidades, diplomáticos y grupos vulnerables (tercera edad, discapacitados, etc) en el bus de la Banda Eduardo Caba o con auspicios de aliados estratégicos por lo que no se consideran montos de inversión
- Nota 3: A partir de la gestión 2022 no se registra monto de inversión debido a la ausencia de presupuesto asignado para este servicio, por lo que no se ejecutaron recursos de inversión específicos

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c48-inversion-numero-de-paseos-y-cantidad-de-personas-que-participaron-del/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=48&o=c`, API `GET cuadro/48`).
