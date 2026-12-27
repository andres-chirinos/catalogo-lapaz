---
type: Dataset
title: NIÑOS VACUNADOS (1) CON TRIPLE SPR DENTRO Y FUERA DEL SERVICIO
description: 'MUNICIPIO DE LA PAZ: NIÑOS VACUNADOS (1) CON TRIPLE SPR DENTRO Y FUERA DEL SERVICIO SEGÚN
  GESTIÓN, 2010 - 2021 (p) ((En número)). Fuente: Ministerio de Salud y Deportes - Sistema Nacional de
  Información en Salud.'
resource: /nodes/c329-ninos-vacunados-1-con-triple-spr-dentro-y-fuera-del-servicio/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c329-ninos-vacunados-1-con-triple-spr-dentro-y-fuera-del-servicio/datapackage.yaml
  title: Contrato Frictionless Data Package de NIÑOS VACUNADOS (1) CON TRIPLE SPR DENTRO Y FUERA DEL SERVICIO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=329&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=329
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c329-ninos-vacunados-1-con-triple-spr-dentro-y-fuera-del-servicio/datapackage.yaml
    sha256: e5cabe66961cc4b543e07a6187cde92f6383af0ae566c280ff2418619260a865
  distributions:
  - path: /nodes/c329-ninos-vacunados-1-con-triple-spr-dentro-y-fuera-del-servicio/data.csv
    sha256: b4cee1e661e9bc4abe4376798bfd52a90646e42efd3cbbe980fb3e4b6084e6bc
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# NIÑOS VACUNADOS (1) CON TRIPLE SPR DENTRO Y FUERA DEL SERVICIO

MUNICIPIO DE LA PAZ: NIÑOS VACUNADOS (1) CON TRIPLE SPR DENTRO Y FUERA DEL SERVICIO SEGÚN GESTIÓN, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `329` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Ministerio de Salud y Deportes - Sistema Nacional de Información en Salud
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-11-16T22:53:14.549Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c329-ninos-vacunados-1-con-triple-spr-dentro-y-fuera-del-servicio/datapackage.yaml) y [`data.csv`](../nodes/c329-ninos-vacunados-1-con-triple-spr-dentro-y-fuera-del-servicio/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Niños entre los 12 y los 23 meses de edad
- (2) La información disponible del SNIS para la gestión 2014, es para el periodo Enero - Septiembre, esto debido al cambio de formulario de actualización de datos que el SNIS implementa a partir de Octubre del 2014
- SPR: Sarampión, Paperas y Rubeola

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c329-ninos-vacunados-1-con-triple-spr-dentro-y-fuera-del-servicio/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=329&o=c`, API `GET cuadro/329`).
