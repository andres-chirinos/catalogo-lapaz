---
type: Dataset
title: CURSOS DE MANIPULACIÓN DE ALIMENTOS POR MES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CURSOS DE MANIPULACIÓN DE ALIMENTOS, 2009 - 2021
  (p) ((En número de personas capacitadas)). Fuente: Despacho Alcalde Muncipal - Intendencia Municipal.'
resource: /nodes/c370-cursos-de-manipulacion-de-alimentos-por-mes/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c370-cursos-de-manipulacion-de-alimentos-por-mes/datapackage.yaml
  title: Contrato Frictionless Data Package de CURSOS DE MANIPULACIÓN DE ALIMENTOS POR MES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=370&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=370
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c370-cursos-de-manipulacion-de-alimentos-por-mes/datapackage.yaml
    sha256: be9b702a4d6e6a3b58c8040aba7cf957f9f06b72971c1632e8776ce67a27b526
  distributions:
  - path: /nodes/c370-cursos-de-manipulacion-de-alimentos-por-mes/data.csv
    sha256: 74c559607606e3b06a194cc322f2e4b519af16158d6fb21ee6e519d2d5d5cff1
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2009-01-01'
      end: '2025-12-31'
---

# CURSOS DE MANIPULACIÓN DE ALIMENTOS POR MES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CURSOS DE MANIPULACIÓN DE ALIMENTOS, 2009 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `370` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Despacho Alcalde Muncipal - Intendencia Municipal
- **Unidad de medida:** (En número de personas capacitadas)
- **Última actualización SIT:** `2026-09-07T20:47:21.498Z`
- **Registros extraídos:** 408 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c370-cursos-de-manipulacion-de-alimentos-por-mes/datapackage.yaml) y [`data.csv`](../nodes/c370-cursos-de-manipulacion-de-alimentos-por-mes/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Hasta la gestión 2013 esta acción fue llevada adelante por la Direccion de Salud, a partir de la gestión 2014 esta acción fue llevada adelante por la Intendencia Municipal
- (1) En la gestión 2024 la Intendencia Municipal pasa a depender de las Subalcaldías, convirtiéndose de esta manera en Intendencia Municipal Macrodistrital
- (2) A partir de la gestión 2025 por Decreto Municipal Nro. 14/2025 de fecha 18/06/2025, las siete unidades de Intendencias Macrodistritales pasan a depender de la Dirección Municipal de Gobernabilidad y a habilitarse una Intendencia Municipal

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c370-cursos-de-manipulacion-de-alimentos-por-mes/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=370&o=c`, API `GET cuadro/370`).
