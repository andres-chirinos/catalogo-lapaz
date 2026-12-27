---
type: Dataset
title: NUEVOS EQUIPAMIENTOS RECREATIVOS Y ORNAMENTALES CONSTRUIDOS A TRAVÉS DE EMAVERDE SEGÚN TIPOLOGÍA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NUEVOS EQUIPAMIENTOS RECREATIVOS Y ORNAMENTALES CONSTRUIDOS
  A TRAVÉS DE EMAVERDE SEGÚN TIPOLOGÍA, 2010 - 2021 (p) ((En número)). Fuente: Empresa Municipal de Áreas
  Verdes, Parques y Forestación.'
resource: /nodes/c558-nuevos-equipamientos-recreativos-y-ornamentales-construidos-a-traves-d/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c558-nuevos-equipamientos-recreativos-y-ornamentales-construidos-a-traves-d/datapackage.yaml
  title: Contrato Frictionless Data Package de NUEVOS EQUIPAMIENTOS RECREATIVOS Y ORNAMENTALES CONSTRUIDOS
    A TRAVÉS DE EMAVERDE SEGÚN TIPOLOGÍA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=558&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=558
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c558-nuevos-equipamientos-recreativos-y-ornamentales-construidos-a-traves-d/datapackage.yaml
    sha256: 94393c82d9e21d3320514f9ad55fa96cc7f85b1d3db4045310bbdde82b6178e6
  distributions:
  - path: /nodes/c558-nuevos-equipamientos-recreativos-y-ornamentales-construidos-a-traves-d/data.csv
    sha256: 4ef9d27548cacf2487d3de03519aa49c797ef9b24ddc2e50cebdcd68bc0d4137
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# NUEVOS EQUIPAMIENTOS RECREATIVOS Y ORNAMENTALES CONSTRUIDOS A TRAVÉS DE EMAVERDE SEGÚN TIPOLOGÍA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NUEVOS EQUIPAMIENTOS RECREATIVOS Y ORNAMENTALES CONSTRUIDOS A TRAVÉS DE EMAVERDE SEGÚN TIPOLOGÍA, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `558` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Empresa Municipal de Áreas Verdes, Parques y Forestación
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-21T20:50:01.553Z`
- **Registros extraídos:** 80 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c558-nuevos-equipamientos-recreativos-y-ornamentales-construidos-a-traves-d/datapackage.yaml) y [`data.csv`](../nodes/c558-nuevos-equipamientos-recreativos-y-ornamentales-construidos-a-traves-d/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Considera otras obras menores como por ejemplo cerramiento de malla al Parque Urbano Central, jardineras pequeñas, infraestructura en vía, obras fluviales y de contención
- (2) Se han considerado proyectos de continuidad de la Gestión 2012 en la Gestión 2013
- (3) Se ha tomado en cuenta los datos que corresponden a remodelaciones y construcciones en la gestión por ejecutadas por las áreas de Mantenimiento y Construcciones

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c558-nuevos-equipamientos-recreativos-y-ornamentales-construidos-a-traves-d/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=558&o=c`, API `GET cuadro/558`).
