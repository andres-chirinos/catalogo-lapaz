---
type: Dataset
title: PERSONAS EN SITUACIÓN DE CALLE ATENDIDAS SEGÚN PROCEDENCIA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PERSONAS EN SITUACIÓN DE CALLE ATENDIDAS SEGÚN PROCEDENCIA,
  2010 - 2021 (p) ((En número)). Fuente: Secretaria Municipal de Desarrollo Humano -Dirección de Atención
  Social Integral -Unidad de Defensoría Municipal.'
resource: /nodes/c101-personas-en-situacion-de-calle-atendidas-segun-procedencia/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c101-personas-en-situacion-de-calle-atendidas-segun-procedencia/datapackage.yaml
  title: Contrato Frictionless Data Package de PERSONAS EN SITUACIÓN DE CALLE ATENDIDAS SEGÚN PROCEDENCIA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=101&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=101
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c101-personas-en-situacion-de-calle-atendidas-segun-procedencia/datapackage.yaml
    sha256: ebc35d34d513c42536cc55957d1633a66fe17d4a71006376a6cc6df7f2299219
  distributions:
  - path: /nodes/c101-personas-en-situacion-de-calle-atendidas-segun-procedencia/data.csv
    sha256: 337ebce58576e8b69091df27dd440cbd6416a02167217448ab2486a941e3063b
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PERSONAS EN SITUACIÓN DE CALLE ATENDIDAS SEGÚN PROCEDENCIA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PERSONAS EN SITUACIÓN DE CALLE ATENDIDAS SEGÚN PROCEDENCIA, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `101` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral -Unidad de Defensoría Municipal
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-11-13T13:12:56.813Z`
- **Registros extraídos:** 320 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c101-personas-en-situacion-de-calle-atendidas-segun-procedencia/datapackage.yaml) y [`data.csv`](../nodes/c101-personas-en-situacion-de-calle-atendidas-segun-procedencia/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Hasta la gestión 2010 las actividades estuvieron a cargo de Oficialía Mayor de Desarrollo Humano
- Nota 2: Hasta mediados de la Gestión 2015 las actividades estuvieron a cargo de la Dirección Especial de Seguridad Ciudadana
- Nota 3: Mediante el Decreto Municipal 16/2015 del 26 de Agosto de 2015 que Aprueba la nueva Estructura Organizativa del Órgano Ejecutivo Municipal de La Paz y el Manual de Organización y Funciones, aplicables para la prosecución de la Gestión 2015. El programa de Atención a Población en situación de calle inicio sus actividades oficialmente en dichas fechas
- Nota 4: En la Gestión 2017 con la nueva Estructura Organizativa del Órgano Ejecutivo Municipal de La Paz y el Manual de Organización y Funciones, aplicables para la prosecución de la Gestión 2017 se fusionan el programa de Atención a Población en Situación de Calle y el programa de Brazo Social, conformándose El programa de Atención a Población en situación de Riesgo Social
- (1) Hace referencia a todas las personas del interior en situación de calle, que estuvieron en la ciudad de La Paz y fueron atendidos a través del convenio por las Comunidades Terapéuticas
- (2) En la Gestión 2021 ya no se cuenta con el convenio con las Asociación Boliviana de Comunidades Terapéuticas

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c101-personas-en-situacion-de-calle-atendidas-segun-procedencia/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=101&o=c`, API `GET cuadro/101`).
