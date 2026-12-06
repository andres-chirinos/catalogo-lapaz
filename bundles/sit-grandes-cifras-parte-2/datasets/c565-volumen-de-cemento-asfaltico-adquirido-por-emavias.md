---
type: Dataset
title: VOLUMEN DE CEMENTO ASFÁLTICO ADQUIRIDO POR EMAVIAS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: VOLUMEN DE CEMENTO ASFÁLTICO ADQUIRIDO POR EMAVÍAS,
  2006 - 2021 (p) ((En toneladas y en bolivianos)). Fuente: Empresa Municipal de Asfaltos y Vías.'
resource: /nodes/c565-volumen-de-cemento-asfaltico-adquirido-por-emavias/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c565-volumen-de-cemento-asfaltico-adquirido-por-emavias/datapackage.yaml
  title: Contrato Frictionless Data Package de VOLUMEN DE CEMENTO ASFÁLTICO ADQUIRIDO POR EMAVIAS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=565&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=565
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c565-volumen-de-cemento-asfaltico-adquirido-por-emavias/datapackage.yaml
    sha256: 9f1ff4e1920f49142262dbf36613eddf8a7e8b261119a2ac1bc06df3d7997654
  distributions:
  - path: /nodes/c565-volumen-de-cemento-asfaltico-adquirido-por-emavias/data.csv
    sha256: 380feedb36b07dccf2e00166573aa98bf31f0bdf44404d54a28eaff8f6bb2764
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2006-01-01'
      end: '2025-12-31'
---

# VOLUMEN DE CEMENTO ASFÁLTICO ADQUIRIDO POR EMAVIAS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: VOLUMEN DE CEMENTO ASFÁLTICO ADQUIRIDO POR EMAVÍAS, 2006 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `565` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Empresa Municipal de Asfaltos y Vías
- **Unidad de medida:** (En toneladas y en bolivianos)
- **Última actualización SIT:** `2026-09-03T19:13:59.328Z`
- **Registros extraídos:** 40 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c565-volumen-de-cemento-asfaltico-adquirido-por-emavias/datapackage.yaml) y [`data.csv`](../nodes/c565-volumen-de-cemento-asfaltico-adquirido-por-emavias/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: La presente certificación corresponde a la información detallada en la gestión 2025, en el entendido que la información anterior a la mencionada gestión, fue validada con certificaciones, informes y con las autoridades correspondientes, en su momento dado
- Nota 2: Los datos de la gestión 2019, 2020, 2021, 2022, 2023, 2024 y 2025 fueron proporcionados por la Gerencia Administrativa Financiera
- (1) El dato de la gestión 2007, corresponde a la donación del Gobierno de Venezuela, consecuentemente el precio fue estimado en función de estadísticas disponibles para el año 2007
- (2) En la gestión 2009, corresponde a donación y compra, consecuentemente el precio fue estimado en función de estadísticas disponibles para el año 2008
- (3) Para la gestión 2010, corresponde al saldo de cemento asfáltico de donación, fue calculado con un precio de 4.074,23 Bs./tn y la compra para el precio de adquisición fue de 7.756,70 Bs./tn
- EMAVIAS: Empresa Municipal de Asfaltos y Vías

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c565-volumen-de-cemento-asfaltico-adquirido-por-emavias/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=565&o=c`, API `GET cuadro/565`).
