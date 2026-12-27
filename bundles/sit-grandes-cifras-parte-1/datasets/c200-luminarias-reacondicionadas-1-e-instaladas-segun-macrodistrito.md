---
type: Dataset
title: LUMINARIAS REACONDICIONADAS (1) E INSTALADAS SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: LUMINARIAS REACONDICIAONADAS E INSTALADAS (1) SEGÚN
  MACRODISTRITO, 2010 - 2021 (p) ((En número de luminarias)). Fuente: Secretaría Municipal de Infraestructura
  Pública - Dirección de Mantenimiento.'
resource: /nodes/c200-luminarias-reacondicionadas-1-e-instaladas-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c200-luminarias-reacondicionadas-1-e-instaladas-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de LUMINARIAS REACONDICIONADAS (1) E INSTALADAS SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=200&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=200
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c200-luminarias-reacondicionadas-1-e-instaladas-segun-macrodistrito/datapackage.yaml
    sha256: 89bdd26e66a017fc51dcafe3776941b8a033d3d3b00eaefb6672416938b72324
  distributions:
  - path: /nodes/c200-luminarias-reacondicionadas-1-e-instaladas-segun-macrodistrito/data.csv
    sha256: da6504495e56faeb999dd17edd5368cd22850b854b25bdf3d4e1a16ac5627697
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# LUMINARIAS REACONDICIONADAS (1) E INSTALADAS SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: LUMINARIAS REACONDICIAONADAS E INSTALADAS (1) SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `200` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Infraestructura Pública - Dirección de Mantenimiento
- **Unidad de medida:** (En número de luminarias)
- **Última actualización SIT:** `2026-10-29T19:53:53.155Z`
- **Registros extraídos:** 144 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c200-luminarias-reacondicionadas-1-e-instaladas-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c200-luminarias-reacondicionadas-1-e-instaladas-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Son aquellas luminarias que luego de ser reparadas a través del reemplazo de algunos de sus componentes están en capacidad de ser nuevamente utilizadas

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c200-luminarias-reacondicionadas-1-e-instaladas-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=200&o=c`, API `GET cuadro/200`).
