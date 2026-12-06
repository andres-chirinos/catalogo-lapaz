---
type: Dataset
title: CASOS ATENDIDOS POR LA LÍNEA DE EMERGENCIA 156 (1) SEGÚN VÍA DE DENUNCIA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CASOS ATENDIDOS POR LA LÍNEA DE EMERGENCIA 156 (1)
  SEGÚN VÍA DE DENUNCIA, 2010 - 2021 (p) ((En número)). Fuente: Secretaria Municipal de Desarrollo Humano
  -Dirección de Atención Social Integral -Unidad de Defensoría Municipal.'
resource: /nodes/c139-casos-atendidos-por-la-linea-de-emergencia-156-1-segun-via-de-denuncia/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c139-casos-atendidos-por-la-linea-de-emergencia-156-1-segun-via-de-denuncia/datapackage.yaml
  title: Contrato Frictionless Data Package de CASOS ATENDIDOS POR LA LÍNEA DE EMERGENCIA 156 (1) SEGÚN
    VÍA DE DENUNCIA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=139&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=139
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c139-casos-atendidos-por-la-linea-de-emergencia-156-1-segun-via-de-denuncia/datapackage.yaml
    sha256: 48a8d01eba932c502268fa4f4c46f50ba4d5f4fd8fb3ff045f7a2f287f3c3cca
  distributions:
  - path: /nodes/c139-casos-atendidos-por-la-linea-de-emergencia-156-1-segun-via-de-denuncia/data.csv
    sha256: dd2f240e3dd3f20553a8611a2efde9437f6f5b21a893b4be089a32c16c40ba24
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CASOS ATENDIDOS POR LA LÍNEA DE EMERGENCIA 156 (1) SEGÚN VÍA DE DENUNCIA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CASOS ATENDIDOS POR LA LÍNEA DE EMERGENCIA 156 (1) SEGÚN VÍA DE DENUNCIA, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `139` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral -Unidad de Defensoría Municipal
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-10T15:26:37.446Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c139-casos-atendidos-por-la-linea-de-emergencia-156-1-segun-via-de-denuncia/datapackage.yaml) y [`data.csv`](../nodes/c139-casos-atendidos-por-la-linea-de-emergencia-156-1-segun-via-de-denuncia/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Línea 156: Atención de Emergencia a Situaciones de Maltrato y Vulneración a Derechos de los Niños, Niñas y Adolescente (NNA's) y las Víctimas de Violencia

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c139-casos-atendidos-por-la-linea-de-emergencia-156-1-segun-via-de-denuncia/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=139&o=c`, API `GET cuadro/139`).
