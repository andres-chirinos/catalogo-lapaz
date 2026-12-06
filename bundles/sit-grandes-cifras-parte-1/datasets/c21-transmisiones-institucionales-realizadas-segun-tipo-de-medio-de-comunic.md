---
type: Dataset
title: TRANSMISIONES INSTITUCIONALES REALIZADAS SEGÚN TIPO DE MEDIO DE COMUNICACIÓN
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: TRANSMISIONES INSTITUCIONALES REALIZADAS, SEGÚN TIPO
  DE MEDIO DE COMUNICACIÓN, 2016 - 2021 (p) ((En número)). Fuente: Despacho Alcalde Municipal - Dirección
  de Comunicación.'
resource: /nodes/c21-transmisiones-institucionales-realizadas-segun-tipo-de-medio-de-comunic/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c21-transmisiones-institucionales-realizadas-segun-tipo-de-medio-de-comunic/datapackage.yaml
  title: Contrato Frictionless Data Package de TRANSMISIONES INSTITUCIONALES REALIZADAS SEGÚN TIPO DE
    MEDIO DE COMUNICACIÓN
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=21&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=21
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c21-transmisiones-institucionales-realizadas-segun-tipo-de-medio-de-comunic/datapackage.yaml
    sha256: a9a7c2a5964eaea372c0cdfbfe5edb9b1189c36587cc3c21d5615a105fc0003e
  distributions:
  - path: /nodes/c21-transmisiones-institucionales-realizadas-segun-tipo-de-medio-de-comunic/data.csv
    sha256: fd28d5c0bfe2cc450102dad2f0b6fd1fe78ed7c297f9151b679793a77315eb11
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2016-01-01'
      end: '2025-12-31'
---

# TRANSMISIONES INSTITUCIONALES REALIZADAS SEGÚN TIPO DE MEDIO DE COMUNICACIÓN

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: TRANSMISIONES INSTITUCIONALES REALIZADAS, SEGÚN TIPO DE MEDIO DE COMUNICACIÓN, 2016 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `21` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Despacho Alcalde Municipal - Dirección de Comunicación
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-10-21T21:14:02.621Z`
- **Registros extraídos:** 20 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c21-transmisiones-institucionales-realizadas-segun-tipo-de-medio-de-comunic/datapackage.yaml) y [`data.csv`](../nodes/c21-transmisiones-institucionales-realizadas-segun-tipo-de-medio-de-comunic/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: En la gestión 2022 y 2023 no se realizaron transmisiones institucionales a través de medios de comunicación tradicionales, debido a la priorización de transmisiones a través de redes sociales
- Nota 2: En la gestión 2024 a partir del 29 de agosto se realizó el Programa radial "El Negro en la calle" emitida por Radio Fides
- Nota 3: En la gestión 2025 se difundió el programa "Dialogando con el Negro" el cual fue retransmitido por Radio Fides

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c21-transmisiones-institucionales-realizadas-segun-tipo-de-medio-de-comunic/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=21&o=c`, API `GET cuadro/21`).
