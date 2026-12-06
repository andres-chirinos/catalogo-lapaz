---
type: Dataset
title: INTERNACIONES HOSPITALARIAS SEGÚN INGRESOS, EGRESOS, FALLECIDOS Y DÍAS CAMA
description: 'MUNICIPIO DE LA PAZ: INTERNACIONES HOSPITALARIAS POR GESTIÓN SEGÚN INGRESOS, EGRESOS, FALLECIDOS
  Y DÍAS CAMA, 2010 - 2021 (p) ((En número)). Fuente: Ministerio de Salud y Deportes - Sistema Nacional
  de Información de Salud.'
resource: /nodes/c330-internaciones-hospitalarias-segun-ingresos-egresos-fallecidos-y-dias-c/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c330-internaciones-hospitalarias-segun-ingresos-egresos-fallecidos-y-dias-c/datapackage.yaml
  title: Contrato Frictionless Data Package de INTERNACIONES HOSPITALARIAS SEGÚN INGRESOS, EGRESOS, FALLECIDOS
    Y DÍAS CAMA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=330&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=330
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c330-internaciones-hospitalarias-segun-ingresos-egresos-fallecidos-y-dias-c/datapackage.yaml
    sha256: 7b0e26b0d08c7e7656488345bb5edb9903756bf3231b93ffcf3cf53c456f6c61
  distributions:
  - path: /nodes/c330-internaciones-hospitalarias-segun-ingresos-egresos-fallecidos-y-dias-c/data.csv
    sha256: 30909fe0b2108d87e1ee102794e0030f937b17f9315f28ef1151f5aa2d2e71d1
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INTERNACIONES HOSPITALARIAS SEGÚN INGRESOS, EGRESOS, FALLECIDOS Y DÍAS CAMA

MUNICIPIO DE LA PAZ: INTERNACIONES HOSPITALARIAS POR GESTIÓN SEGÚN INGRESOS, EGRESOS, FALLECIDOS Y DÍAS CAMA, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `330` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Ministerio de Salud y Deportes - Sistema Nacional de Información de Salud
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-11-16T21:20:10.228Z`
- **Registros extraídos:** 64 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c330-internaciones-hospitalarias-segun-ingresos-egresos-fallecidos-y-dias-c/datapackage.yaml) y [`data.csv`](../nodes/c330-internaciones-hospitalarias-segun-ingresos-egresos-fallecidos-y-dias-c/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Días cama hace referencia al total de días de internación de la persona en el Hospital del Sistema de Salud
- Nota 2: Los datos son extraídos del SNIS y comprenden centros de salud públicos, privados y de convenio
- Nota 3: Información obtenida a partir de la información del Formulartio 301-A Producción de Servicios
- (1) Para la gestión 2010 no existen datos en el SNIS
- (2) La información disponible del SNIS para la gestión 2014, es para el periodo Enero - Septiembre, esto debido al cambio de formulario de actualización de datos que el SNIS implementa a partir de Octubre del 2014
- SNIS: Sistema Nacional de Información de Salud
- n.d.: No disponible

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c330-internaciones-hospitalarias-segun-ingresos-egresos-fallecidos-y-dias-c/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=330&o=c`, API `GET cuadro/330`).
