---
type: Dataset
title: LICENCIAS DE FUNCIONAMIENTO EMITIDAS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: LICENCIAS DE FUNCIONAMIENTO EMITIDAS, 2010 - 2021
  (p) ((En número de licencias y bolivianos)). Fuente: Secretaría Ejecutiva Municipal - Dirección de Actividades
  Económicas, Promoción de Inversión y Turismo.'
resource: /nodes/c372-licencias-de-funcionamiento-emitidas/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c372-licencias-de-funcionamiento-emitidas/datapackage.yaml
  title: Contrato Frictionless Data Package de LICENCIAS DE FUNCIONAMIENTO EMITIDAS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=372&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=372
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c372-licencias-de-funcionamiento-emitidas/datapackage.yaml
    sha256: e5a3756d555bf098f0c52fdbf3c826edfa782aa4da64bdb8ac6d267865cbf225
  distributions:
  - path: /nodes/c372-licencias-de-funcionamiento-emitidas/data.csv
    sha256: 11ee6bb0169a4355e5a615e9de2e02b3f78ce60b8d44f249bb69b477b28d7011
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# LICENCIAS DE FUNCIONAMIENTO EMITIDAS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: LICENCIAS DE FUNCIONAMIENTO EMITIDAS, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `372` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Ejecutiva Municipal - Dirección de Actividades Económicas, Promoción de Inversión y Turismo
- **Unidad de medida:** (En número de licencias y bolivianos)
- **Última actualización SIT:** `2026-09-11T15:13:16.993Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c372-licencias-de-funcionamiento-emitidas/datapackage.yaml) y [`data.csv`](../nodes/c372-licencias-de-funcionamiento-emitidas/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: La Administración Tributaria Municipal, en el marco de sus competencias, es la gerente del sistema Génesis II, por ende es la única instancia con acceso al base de datos de la recaudación por concepto de la patente de funcionamiento anual
- Nota 2: Desde la gestión 2020, esta instancia ya no cuenta con información de recaudaciones, siendo la Administración Tributaria Municipal la instancia competente que administra y resguarda dicha información, en su calidad de entidad recaudadora
- s.d.: Dato no disponible

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c372-licencias-de-funcionamiento-emitidas/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=372&o=c`, API `GET cuadro/372`).
