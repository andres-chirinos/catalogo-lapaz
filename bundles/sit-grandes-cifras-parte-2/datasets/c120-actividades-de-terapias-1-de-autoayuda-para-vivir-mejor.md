---
type: Dataset
title: ACTIVIDADES DE TERAPIAS (1) DE AUTOAYUDA "PARA VIVIR MEJOR"
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ACTIVIDADES DE TERAPIAS DE AUTOAYUDA ''PARA VIVIR
  MEJOR'', 2011 - 2021 (p) (1) ((En número de personas)). Fuente: Secretaria Municipal de Desarrollo Humano
  -Dirección de Atención Social Integral -Unidad del Adulto Mayor.'
resource: /nodes/c120-actividades-de-terapias-1-de-autoayuda-para-vivir-mejor/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c120-actividades-de-terapias-1-de-autoayuda-para-vivir-mejor/datapackage.yaml
  title: Contrato Frictionless Data Package de ACTIVIDADES DE TERAPIAS (1) DE AUTOAYUDA "PARA VIVIR MEJOR"
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=120&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=120
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c120-actividades-de-terapias-1-de-autoayuda-para-vivir-mejor/datapackage.yaml
    sha256: 7b0f6d697806d12f7e5af381e5a1b7b395cea8dedde2cc4deaf816d514657ad5
  distributions:
  - path: /nodes/c120-actividades-de-terapias-1-de-autoayuda-para-vivir-mejor/data.csv
    sha256: 7bdd6e0b0fa9b465d51d6642f9bcffaf0c1221ba9f945e15f78db18be9978cbd
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2011-01-01'
      end: '2025-12-31'
---

# ACTIVIDADES DE TERAPIAS (1) DE AUTOAYUDA "PARA VIVIR MEJOR"

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ACTIVIDADES DE TERAPIAS DE AUTOAYUDA 'PARA VIVIR MEJOR', 2011 - 2021 (p) (1).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `120` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral -Unidad del Adulto Mayor
- **Unidad de medida:** (En número de personas)
- **Última actualización SIT:** `2026-11-13T13:46:16.325Z`
- **Registros extraídos:** 30 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c120-actividades-de-terapias-1-de-autoayuda-para-vivir-mejor/datapackage.yaml) y [`data.csv`](../nodes/c120-actividades-de-terapias-1-de-autoayuda-para-vivir-mejor/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Las Terapias de autoayuda se implementan en las Casas Comunales del Adulto Mayor
- (2) Se especifica el nombre correcto, porque no se realiza rehabilitación
- (3) Las terapias para los discapacitados se reporto hasta la gestión 2015
- (4) Corresponde al trabajo de las casas y espacios comunales dentro el programa 'Yo si Puedo' en las áreas de 1. Salud; 2.Educación; 3.Terapia Ocupacional; 4.Área de Esparcimiento y Recreación

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c120-actividades-de-terapias-1-de-autoayuda-para-vivir-mejor/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=120&o=c`, API `GET cuadro/120`).
