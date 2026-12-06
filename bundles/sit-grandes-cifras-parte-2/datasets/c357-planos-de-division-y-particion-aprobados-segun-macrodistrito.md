---
type: Dataset
title: PLANOS DE DIVISIÓN Y PARTICIÓN APROBADOS SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PLANOS DE DIVISIÓN Y PARTICIÓN APROBADOS SEGÚN MACRODISTRITO,
  2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Planificación - Dirección de Desarrollo
  y Administración Territorial.'
resource: /nodes/c357-planos-de-division-y-particion-aprobados-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c357-planos-de-division-y-particion-aprobados-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de PLANOS DE DIVISIÓN Y PARTICIÓN APROBADOS SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=357&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=357
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c357-planos-de-division-y-particion-aprobados-segun-macrodistrito/datapackage.yaml
    sha256: a9ea16f74bb1cbaefaba29f81b00f788cf47a681910af2783b20a78f5905412a
  distributions:
  - path: /nodes/c357-planos-de-division-y-particion-aprobados-segun-macrodistrito/data.csv
    sha256: bc177c1e8156ed73af8206f273e3b2c7f625e4e34156bcea5d53be76ac475a98
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PLANOS DE DIVISIÓN Y PARTICIÓN APROBADOS SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PLANOS DE DIVISIÓN Y PARTICIÓN APROBADOS SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `357` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Desarrollo y Administración Territorial
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-04-06T14:30:11.490Z`
- **Registros extraídos:** 112 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c357-planos-de-division-y-particion-aprobados-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c357-planos-de-division-y-particion-aprobados-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Entre las gestiones 2010 y 2012, la información fue proporcionada por las Unidades de Administración Territorial de las Subalcaldías Urbanas
- (2) A partir de la gestión 2013 la informacion es obtenida del SIMGEP, sistema donde se procesa informacion de trámites digitales
- (3) Los Servicios Integrados de Administración Territorial y el Módulo de Trámites Territoriales como parte del Sistema de Información Territorial SITv3 se aprobaron mediante Resolución Administrativa Nº 015/2018 de la Secretaría Municipal de Planificación para el Desarrollo en fecha 05 de noviembre de 2018
- SIMGEP: Sistema Municipal de Gestión de Procesos

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c357-planos-de-division-y-particion-aprobados-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=357&o=c`, API `GET cuadro/357`).
