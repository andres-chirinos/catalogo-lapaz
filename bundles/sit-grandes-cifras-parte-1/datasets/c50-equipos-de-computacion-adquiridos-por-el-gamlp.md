---
type: Dataset
title: EQUIPOS DE COMPUTACIÓN ADQUIRIDOS POR EL GAMLP
description: 'GEQUIPOS DE COMPUTACIÓN ADQUIRIDOS POR EL GAMLP ((En número)). Fuente: Secretaría Ejecutiva
  Municipal Gestión Eficiente - Dirección de Tecnologías.'
resource: /nodes/c50-equipos-de-computacion-adquiridos-por-el-gamlp/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c50-equipos-de-computacion-adquiridos-por-el-gamlp/datapackage.yaml
  title: Contrato Frictionless Data Package de EQUIPOS DE COMPUTACIÓN ADQUIRIDOS POR EL GAMLP
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=50&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=50
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c50-equipos-de-computacion-adquiridos-por-el-gamlp/datapackage.yaml
    sha256: 9004527f015f5dc7d086a4ab4209c536b8ec09e55a102a82e1c24566a8326125
  distributions:
  - path: /nodes/c50-equipos-de-computacion-adquiridos-por-el-gamlp/data.csv
    sha256: b7c28d4f2068b13688938b93c8d891a56be49ad390c65f7afeced88c6079990f
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# EQUIPOS DE COMPUTACIÓN ADQUIRIDOS POR EL GAMLP

GEQUIPOS DE COMPUTACIÓN ADQUIRIDOS POR EL GAMLP.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `50` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Ejecutiva Municipal Gestión Eficiente - Dirección de Tecnologías
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-10T12:13:51.157Z`
- **Registros extraídos:** 352 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c50-equipos-de-computacion-adquiridos-por-el-gamlp/datapackage.yaml) y [`data.csv`](../nodes/c50-equipos-de-computacion-adquiridos-por-el-gamlp/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Durante las gestiones 2013 y 2014 se compraron equipos de computación con fondos IDH, para equipar a diferentes Unidades Educativas
- (1) No especificados: Impresoras, Escáneres, Monitores Sueltos, Tabletas y Dispositivos POS
- Nota 2: No hubo adquisiciones de equipos de computación, por recortes presupuestarios en el GAMLP

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c50-equipos-de-computacion-adquiridos-por-el-gamlp/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=50&o=c`, API `GET cuadro/50`).
