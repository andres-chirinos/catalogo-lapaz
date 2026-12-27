---
type: Dataset
title: MATRIMONIOS POR AÑO DE INSCRIPCIÓN SEGÚN SEXO Y GRUPOS DE EDAD
description: 'MUNICIPIO DE LA PAZ: MATRIMONIOS POR AÑO DE INSCRIPCIÓN SEGÚN SEXO Y GRUPOS DE EDAD, 2010
  - 2021 (p) ((En número)). Fuente: Dirección Nacional de Servicio de Registro Cívico - Departamento de
  Tecnologías y Registro Cívico.'
resource: /nodes/c270-matrimonios-por-ano-de-inscripcion-segun-sexo-y-grupos-de-edad/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c270-matrimonios-por-ano-de-inscripcion-segun-sexo-y-grupos-de-edad/datapackage.yaml
  title: Contrato Frictionless Data Package de MATRIMONIOS POR AÑO DE INSCRIPCIÓN SEGÚN SEXO Y GRUPOS
    DE EDAD
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=270&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=270
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c270-matrimonios-por-ano-de-inscripcion-segun-sexo-y-grupos-de-edad/datapackage.yaml
    sha256: cf4646f9f21faacd1746f7212035623b5c8b312e3bb5803227bd4902ba332f23
  distributions:
  - path: /nodes/c270-matrimonios-por-ano-de-inscripcion-segun-sexo-y-grupos-de-edad/data.csv
    sha256: dfcb7bb41261d911231ed27483444424110e87535408ce5f4e22f3167b5d274d
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# MATRIMONIOS POR AÑO DE INSCRIPCIÓN SEGÚN SEXO Y GRUPOS DE EDAD

MUNICIPIO DE LA PAZ: MATRIMONIOS POR AÑO DE INSCRIPCIÓN SEGÚN SEXO Y GRUPOS DE EDAD, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `270` (Capítulo 2: Información General)
- **Fuente institucional:** Dirección Nacional de Servicio de Registro Cívico - Departamento de Tecnologías y Registro Cívico
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-29T14:21:15.911Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c270-matrimonios-por-ano-de-inscripcion-segun-sexo-y-grupos-de-edad/datapackage.yaml) y [`data.csv`](../nodes/c270-matrimonios-por-ano-de-inscripcion-segun-sexo-y-grupos-de-edad/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Elaborado con la Base de Datos del Registro Civil

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c270-matrimonios-por-ano-de-inscripcion-segun-sexo-y-grupos-de-edad/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=270&o=c`, API `GET cuadro/270`).
