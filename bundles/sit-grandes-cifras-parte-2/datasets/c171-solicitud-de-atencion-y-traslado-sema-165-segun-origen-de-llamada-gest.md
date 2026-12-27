---
type: Dataset
title: SOLICITUD DE ATENCIÓN Y TRASLADO SEMA 165, SEGÚN ORIGEN DE LLAMADA, GESTIONES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: SOLICITUD DE ATENCIÓN Y TRASLADO SEMA 165, SEGÚN
  ORIGEN DE LLAMADA, GESTIONES 2010 - 2021 (p) ((En número y porcentaje)). Fuente: Secretaría Municipal
  de Desarrollo Humano - Dirección de Salud y Deportes.'
resource: /nodes/c171-solicitud-de-atencion-y-traslado-sema-165-segun-origen-de-llamada-gest/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c171-solicitud-de-atencion-y-traslado-sema-165-segun-origen-de-llamada-gest/datapackage.yaml
  title: Contrato Frictionless Data Package de SOLICITUD DE ATENCIÓN Y TRASLADO SEMA 165, SEGÚN ORIGEN
    DE LLAMADA, GESTIONES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=171&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=171
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c171-solicitud-de-atencion-y-traslado-sema-165-segun-origen-de-llamada-gest/datapackage.yaml
    sha256: 4adfb60dd1376f326f69450d3a04b01e4dfed6ee87bc6b379f2690754c7e3a4a
  distributions:
  - path: /nodes/c171-solicitud-de-atencion-y-traslado-sema-165-segun-origen-de-llamada-gest/data.csv
    sha256: 28178c5596d6cf185625cf3ae8bbfaf78ea39d7d563a6c739100611ae0b62d2e
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# SOLICITUD DE ATENCIÓN Y TRASLADO SEMA 165, SEGÚN ORIGEN DE LLAMADA, GESTIONES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: SOLICITUD DE ATENCIÓN Y TRASLADO SEMA 165, SEGÚN ORIGEN DE LLAMADA, GESTIONES 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `171` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes
- **Unidad de medida:** (En número y porcentaje)
- **Última actualización SIT:** `2026-05-26T15:15:54.346Z`
- **Registros extraídos:** 192 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c171-solicitud-de-atencion-y-traslado-sema-165-segun-origen-de-llamada-gest/datapackage.yaml) y [`data.csv`](../nodes/c171-solicitud-de-atencion-y-traslado-sema-165-segun-origen-de-llamada-gest/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- SEMA: Servicio Municipal de Ambulancia

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c171-solicitud-de-atencion-y-traslado-sema-165-segun-origen-de-llamada-gest/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=171&o=c`, API `GET cuadro/171`).
