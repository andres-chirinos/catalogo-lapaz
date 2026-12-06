---
type: Dataset
title: BARRIDO REALIZADO SEGÚN EMPRESA DE ASEO URBANO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: BARRIDO REALIZADO SEGÚN EMPRESA DE ASEO URBANO, 2010
  - 2021 (p) ((En kilómetros)). Fuente: Sistema de Regulación y Supervisión Municipal.'
resource: /nodes/c505-barrido-realizado-segun-empresa-de-aseo-urbano/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c505-barrido-realizado-segun-empresa-de-aseo-urbano/datapackage.yaml
  title: Contrato Frictionless Data Package de BARRIDO REALIZADO SEGÚN EMPRESA DE ASEO URBANO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=505&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=505
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c505-barrido-realizado-segun-empresa-de-aseo-urbano/datapackage.yaml
    sha256: 4994ffe8d5b43700511c32b78ccf8e532eea3b464f207ac9455b9794b6288746
  distributions:
  - path: /nodes/c505-barrido-realizado-segun-empresa-de-aseo-urbano/data.csv
    sha256: 3985c4afddb8e4f9c691553f0270dab6f7690201ec82cddc095198a83b087094
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# BARRIDO REALIZADO SEGÚN EMPRESA DE ASEO URBANO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: BARRIDO REALIZADO SEGÚN EMPRESA DE ASEO URBANO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `505` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Sistema de Regulación y Supervisión Municipal
- **Unidad de medida:** (En kilómetros)
- **Última actualización SIT:** `2026-10-14T21:47:02.755Z`
- **Registros extraídos:** 80 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c505-barrido-realizado-segun-empresa-de-aseo-urbano/datapackage.yaml) y [`data.csv`](../nodes/c505-barrido-realizado-segun-empresa-de-aseo-urbano/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Saneamiento y Servicios Ambientales S.A. - SABENPE S.A.
- (2) Ingeniera de Servicios y Saneamiento Ambiental Ltda. - ISSA Ltda.
- (3) Se incluye el kilometraje de barrido mecanizado
- (4) La empresa TERSA S.A. culmino su contrato en el 01 de octubre 2024
- (5) La empresa TREBOL S.A. inicia su contrato en el 02 de octubre 2024

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c505-barrido-realizado-segun-empresa-de-aseo-urbano/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=505&o=c`, API `GET cuadro/505`).
