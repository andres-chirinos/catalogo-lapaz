---
type: Dataset
title: ACTIVIDADES Y POBLACIÓN BENEFICIADA DENTRO EL PROGRAMA DEPORTE RECREATIVO SEGÚN ACTIVIDAD
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NÚMERO DE ACTIVIDADES Y POBLACIÓN BENEFICIADA DENTRO
  EL PROGRAMA DEPORTE RECREATIVO SEGÚN ACTIVIDAD, 2010 - 2021 (p) ((En número de actividades y personas)).
  Fuente: Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes.'
resource: /nodes/c146-actividades-y-poblacion-beneficiada-dentro-el-programa-deporte-recreat/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c146-actividades-y-poblacion-beneficiada-dentro-el-programa-deporte-recreat/datapackage.yaml
  title: Contrato Frictionless Data Package de ACTIVIDADES Y POBLACIÓN BENEFICIADA DENTRO EL PROGRAMA
    DEPORTE RECREATIVO SEGÚN ACTIVIDAD
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=146&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=146
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c146-actividades-y-poblacion-beneficiada-dentro-el-programa-deporte-recreat/datapackage.yaml
    sha256: 7da867643ebee65493cc898ff3022ddcbec9fdec680dfe8edf15491a97360d3f
  distributions:
  - path: /nodes/c146-actividades-y-poblacion-beneficiada-dentro-el-programa-deporte-recreat/data.csv
    sha256: bae908c131ab501834d958d614a1c499d50fe7384bc67b729822e6b56958731b
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# ACTIVIDADES Y POBLACIÓN BENEFICIADA DENTRO EL PROGRAMA DEPORTE RECREATIVO SEGÚN ACTIVIDAD

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NÚMERO DE ACTIVIDADES Y POBLACIÓN BENEFICIADA DENTRO EL PROGRAMA DEPORTE RECREATIVO SEGÚN ACTIVIDAD, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `146` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes
- **Unidad de medida:** (En número de actividades y personas)
- **Última actualización SIT:** `2026-05-21T16:26:53.357Z`
- **Registros extraídos:** 416 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c146-actividades-y-poblacion-beneficiada-dentro-el-programa-deporte-recreat/datapackage.yaml) y [`data.csv`](../nodes/c146-actividades-y-poblacion-beneficiada-dentro-el-programa-deporte-recreat/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Estas actividades se movieron al programa Implementación de olimpiadas y actividades para el Bicentenario
- (2) Actividades Implementadas desde la gestión 2011
- (3) Actividad Implementada en la gestión 2018
- (4) Actividad se dio continuidad en la gestión 2019
- n.a.: No aplica
- n.r.: No se realizo (por emergencia COVID-19)

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c146-actividades-y-poblacion-beneficiada-dentro-el-programa-deporte-recreat/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=146&o=c`, API `GET cuadro/146`).
