---
type: Dataset
title: PERSONAS CON DISCAPACIDAD ATENDIDAS POR TIPOLOGÍA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PERSONAS CON DISCAPACIDAD ATENDIDAS POR TIPOLOGÍA,
  2010 - 2021 (p) ((En número)). Fuente: Secretaria Municipal de Desarrollo Humano -Dirección de Atención
  Social Integral -Unidad de Personas con Discapacidad.'
resource: /nodes/c122-personas-con-discapacidad-atendidas-por-tipologia/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c122-personas-con-discapacidad-atendidas-por-tipologia/datapackage.yaml
  title: Contrato Frictionless Data Package de PERSONAS CON DISCAPACIDAD ATENDIDAS POR TIPOLOGÍA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=122&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=122
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c122-personas-con-discapacidad-atendidas-por-tipologia/datapackage.yaml
    sha256: be4b98b6a2d38e37e91a01265126a570ccb8fcf630382d2ed5fb30a41e9297d7
  distributions:
  - path: /nodes/c122-personas-con-discapacidad-atendidas-por-tipologia/data.csv
    sha256: f722e918ef9c03b2ce3abbb5bac76991c6af08654371fb3063c18af376608caf
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PERSONAS CON DISCAPACIDAD ATENDIDAS POR TIPOLOGÍA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PERSONAS CON DISCAPACIDAD ATENDIDAS POR TIPOLOGÍA, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `122` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral -Unidad de Personas con Discapacidad
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-24T22:19:48.254Z`
- **Registros extraídos:** 96 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c122-personas-con-discapacidad-atendidas-por-tipologia/datapackage.yaml) y [`data.csv`](../nodes/c122-personas-con-discapacidad-atendidas-por-tipologia/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: De acuerdo a la ley 223 Ley General para Personas con Discapacidad, en sus definiciones a partir del 2012 se implementa la siguiente tipología: 1. Discapacidad intelectual; 2. Discapacidad física:3. Discapacidad Auditiva; 4. Discapacidad Visual; 5. Discapacidad Múltiple; 6. Discapacidad Mental o/y Psicosocial
- (1) A partir de 2012, la atención a Personas con Discapacidad es realizada por el PAIAM y las Casas y Espacios de la Inclusión que realizan atención diferenciada de acuerdo a necesidades de Rehabilitación, orientación, e información integral
- (2) A partir de diciembre de 2014, la atención a las personas con discapacidad se realiza por medio de los Centros Municipales de Rehabilitación para personas con Discapacidad Inti Wawa, con el enfoque rehabilitación basada en la comunidad
- (3) En la gestión 2017, se realiza una reestructuración de los Centros Inti Wawa, definiendo una línea acorde a las funciones de la Secretaría Municipal de Desarrollo Social. Por tal razón, los Centros Municipales pasan a denominarse "Escuela de Familias Ajayu" con el objetivo de brindar atención y apoyo integral a las personas con discapacidad y a sus familias, para la inclusión social y el ejercicio pleno de sus derechos, promoviendo una mejor calidad de vida, con enfoque sistémico y humanista
- (4) En la gestión 2019, se presenta los datos de beneficiados del pago del bono y la atención de las escuelas de familia con discapacidad "Ajayu"
- (5) En la gestión 2020, se identifica los datos de beneficiados del pago del bono y la atención de las escuelas de familia con discapacidad "Ajayu" de manera virtual
- (6) El incremento en la gestión 2023 viene dado a que el Sistema de Registro Nacional de Personas con Discapacidad está en permanente actualización, muchos usuarios que se presentan al Servicio de Atención y Orientación con carnet de discapacidad solicitan los requisitos para el pago del bono de discapacidad. También, se solicita información sobre el Centro de Apoyo

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c122-personas-con-discapacidad-atendidas-por-tipologia/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=122&o=c`, API `GET cuadro/122`).
