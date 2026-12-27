---
type: Dataset
title: PLATAFORMA DE ACELERACIÓN DE EMPRESAS - ENCUENTRO EMPRESARIAL
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PLATAFORMA DE ACELERACIÓN DE EMPRESAS - ENCUENTRO
  EMPRESARIAL 2018- 2021 (p) ((En número de unidades económicas y en Dólares Americanos)). Fuente: Secretaría
  Ejecutiva Municipal - Dirección de Actividades Económicas, Promoción de Inversiones y Turismo.'
resource: /nodes/c398-plataforma-de-aceleracion-de-empresas-encuentro-empresarial/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c398-plataforma-de-aceleracion-de-empresas-encuentro-empresarial/datapackage.yaml
  title: Contrato Frictionless Data Package de PLATAFORMA DE ACELERACIÓN DE EMPRESAS - ENCUENTRO EMPRESARIAL
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=398&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=398
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c398-plataforma-de-aceleracion-de-empresas-encuentro-empresarial/datapackage.yaml
    sha256: 5150eea41d3f48030b7409563a71e2751f99a18b0061505a28d8bfb0a24b3aa8
  distributions:
  - path: /nodes/c398-plataforma-de-aceleracion-de-empresas-encuentro-empresarial/data.csv
    sha256: 22d54c52638409a9c6efb279e8921720988a0b643120a384cb1fb91afb53e549
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2018-01-01'
      end: '2025-12-31'
---

# PLATAFORMA DE ACELERACIÓN DE EMPRESAS - ENCUENTRO EMPRESARIAL

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PLATAFORMA DE ACELERACIÓN DE EMPRESAS - ENCUENTRO EMPRESARIAL 2018- 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `398` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Ejecutiva Municipal - Dirección de Actividades Económicas, Promoción de Inversiones y Turismo
- **Unidad de medida:** (En número de unidades económicas y en Dólares Americanos)
- **Última actualización SIT:** `2026-09-07T20:38:34.142Z`
- **Registros extraídos:** 56 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c398-plataforma-de-aceleracion-de-empresas-encuentro-empresarial/datapackage.yaml) y [`data.csv`](../nodes/c398-plataforma-de-aceleracion-de-empresas-encuentro-empresarial/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: En la gestión 2020 se llevó a cabo la 3ra y 4ta versión del Encuentro Empresarial; en la gestión 2021 se realizó el evento "Café Empresarial" (5ta versión); en 2022 se realizo el show room de productos ecológicos y el 2023 se realizó 2 eventos de networking en los rubros de cosmética natural, belleza, textiles de alpaca y alta moda.
- (1) El monto de la intención de negocio es definido en el evento y se pretende concretar el negocio de manera inmediata
- (2) El monto de la intención de negocio es definido en el evento y se pretende concretar el negocio en un plazo mayor a un año
- (3) En la gestión 2025, no se organizó alguna actividad relacional a Networking, Encuentro Empresarial, ni rueda de negocios por lo que no se reportaron datos

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c398-plataforma-de-aceleracion-de-empresas-encuentro-empresarial/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=398&o=c`, API `GET cuadro/398`).
