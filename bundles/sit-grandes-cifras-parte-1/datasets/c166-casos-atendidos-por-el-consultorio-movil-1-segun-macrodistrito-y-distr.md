---
type: Dataset
title: CASOS ATENDIDOS POR EL CONSULTORIO MÓVIL (1) SEGÚN MACRODISTRITO Y DISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CASOS ATENDIDOS POR EL CONSULTORIO MÓVIL (1) SEGÚN
  MACRODISTRITO Y DISTRITO, 2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Desarrollo
  Humano - Dirección de Salud y Deportes.'
resource: /nodes/c166-casos-atendidos-por-el-consultorio-movil-1-segun-macrodistrito-y-distr/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c166-casos-atendidos-por-el-consultorio-movil-1-segun-macrodistrito-y-distr/datapackage.yaml
  title: Contrato Frictionless Data Package de CASOS ATENDIDOS POR EL CONSULTORIO MÓVIL (1) SEGÚN MACRODISTRITO
    Y DISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=166&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=166
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c166-casos-atendidos-por-el-consultorio-movil-1-segun-macrodistrito-y-distr/datapackage.yaml
    sha256: e7a03625f599b83233064cfa0c08bef3955022c11c5c4af3d8a3ad2086d4cee1
  distributions:
  - path: /nodes/c166-casos-atendidos-por-el-consultorio-movil-1-segun-macrodistrito-y-distr/data.csv
    sha256: 44499be4b706a018831e434e19e26178dba46d823d0b4fd4be413f886500080c
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CASOS ATENDIDOS POR EL CONSULTORIO MÓVIL (1) SEGÚN MACRODISTRITO Y DISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CASOS ATENDIDOS POR EL CONSULTORIO MÓVIL (1) SEGÚN MACRODISTRITO Y DISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `166` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-05-26T14:54:29.424Z`
- **Registros extraídos:** 160 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c166-casos-atendidos-por-el-consultorio-movil-1-segun-macrodistrito-y-distr/datapackage.yaml) y [`data.csv`](../nodes/c166-casos-atendidos-por-el-consultorio-movil-1-segun-macrodistrito-y-distr/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Se consideran atenciones del consultorio móvil a las acciones de prevención de enfermedades y contagios, a los servicios de promoción de la salud y a la atención de pacientes bajo cronograma establecido con las redes de salud y las organizaciones sociales

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c166-casos-atendidos-por-el-consultorio-movil-1-segun-macrodistrito-y-distr/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=166&o=c`, API `GET cuadro/166`).
