---
type: Dataset
title: ATENCIÓN DE LA RED SEMA 165 SEGÚN TIPO DE SEGURO DEL PACIENTE
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ATENCIÓN DE LA RED SEMA 165 SEGÚN TIPO DE SEGURO
  DEL PACIENTE, 2010-2022 (p) ((En número y porcentaje)). Fuente: Secretaría Municipal de Desarrollo Humano
  - Dirección de Salud y Deportes.'
resource: /nodes/c169-atencion-de-la-red-sema-165-segun-tipo-de-seguro-del-paciente/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c169-atencion-de-la-red-sema-165-segun-tipo-de-seguro-del-paciente/datapackage.yaml
  title: Contrato Frictionless Data Package de ATENCIÓN DE LA RED SEMA 165 SEGÚN TIPO DE SEGURO DEL PACIENTE
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=169&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=169
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c169-atencion-de-la-red-sema-165-segun-tipo-de-seguro-del-paciente/datapackage.yaml
    sha256: f17220c6a95f530dcf8a30532566fe73a6fcf36b2365de0e869c5cfadb7275f8
  distributions:
  - path: /nodes/c169-atencion-de-la-red-sema-165-segun-tipo-de-seguro-del-paciente/data.csv
    sha256: a099c6c5eccc212fc00a0a39a5911b8d683730b823e3bc0a6bc2d847b8ef11ab
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# ATENCIÓN DE LA RED SEMA 165 SEGÚN TIPO DE SEGURO DEL PACIENTE

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ATENCIÓN DE LA RED SEMA 165 SEGÚN TIPO DE SEGURO DEL PACIENTE, 2010-2022 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `169` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes
- **Unidad de medida:** (En número y porcentaje)
- **Última actualización SIT:** `2026-05-26T15:11:29.296Z`
- **Registros extraídos:** 192 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c169-atencion-de-la-red-sema-165-segun-tipo-de-seguro-del-paciente/datapackage.yaml) y [`data.csv`](../nodes/c169-atencion-de-la-red-sema-165-segun-tipo-de-seguro-del-paciente/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: A partir del año 2020 la ley 1152 conjunciona SUMI y SSPAM
- Nota 2: A partir del año 2020 con la Ley 1152 se modifica la Ley 475 dando lugar al Sistema Único de Salud
- Nota 3: Debido a la reduccion de unidades en la Red SEMA, para la gestión 2021 la reduccion de casos es menor
- S.U.M.I.: Seguro Universal Materno Infantil
- SSPAM: Seguro de Salud para el adulto mayor
- C.N.S.: Caja Nacional de salud
- S.O.A.T: Seguro Obligatorio de Accidentes de Tránsito
- SUS: Sistema Único de Salud

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c169-atencion-de-la-red-sema-165-segun-tipo-de-seguro-del-paciente/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=169&o=c`, API `GET cuadro/169`).
