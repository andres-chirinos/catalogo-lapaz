---
type: Dataset
title: CASOS ATENDIDOS POR EL PROGRAMA BRAZO SOCIAL SEGÚN TIPO DE AYUDA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CASOS ATENDIDOS POR EL PROGRAMA BRAZO SOCIAL SEGÚN
  TIPO DE AYUDA 2011 - 2021 (p) ((En número de casos atendidos)). Fuente: Secretaria Municipal de Desarrollo
  Humano -Dirección de Atención Social Integral -Unidad de Defensoría Municipal.'
resource: /nodes/c103-casos-atendidos-por-el-programa-brazo-social-segun-tipo-de-ayuda/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c103-casos-atendidos-por-el-programa-brazo-social-segun-tipo-de-ayuda/datapackage.yaml
  title: Contrato Frictionless Data Package de CASOS ATENDIDOS POR EL PROGRAMA BRAZO SOCIAL SEGÚN TIPO
    DE AYUDA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=103&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=103
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c103-casos-atendidos-por-el-programa-brazo-social-segun-tipo-de-ayuda/datapackage.yaml
    sha256: 31c571f2f20f9507e2e11c753005b251ce38ff764da154b05184d2a7fc9e8431
  distributions:
  - path: /nodes/c103-casos-atendidos-por-el-programa-brazo-social-segun-tipo-de-ayuda/data.csv
    sha256: a18f7f6ce068a23b89e9f377c4bfd51df9af5a14dfa987038dcf6292c8f84584
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2011-01-01'
      end: '2025-12-31'
---

# CASOS ATENDIDOS POR EL PROGRAMA BRAZO SOCIAL SEGÚN TIPO DE AYUDA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CASOS ATENDIDOS POR EL PROGRAMA BRAZO SOCIAL SEGÚN TIPO DE AYUDA 2011 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `103` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral -Unidad de Defensoría Municipal
- **Unidad de medida:** (En número de casos atendidos)
- **Última actualización SIT:** `2026-11-13T13:59:30.974Z`
- **Registros extraídos:** 300 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c103-casos-atendidos-por-el-programa-brazo-social-segun-tipo-de-ayuda/datapackage.yaml) y [`data.csv`](../nodes/c103-casos-atendidos-por-el-programa-brazo-social-segun-tipo-de-ayuda/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Dada la demanda de personas de escasos recursos, se incrementa los ítems correspondientes a Dotación de pañales, informes sociales, apoyo psicológico, albergue temporal. Interdepartamentales e interprovinciales y otros. Se debe toman en cuenta que se atendieron 680 demandas de atención a 459 usuarios considerando que a varios caso se brindo mas de una atención especifica
- Nota 2: Programa Brazo Social - Asistencia Humanitaria
- n.d.: No disponible

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c103-casos-atendidos-por-el-programa-brazo-social-segun-tipo-de-ayuda/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=103&o=c`, API `GET cuadro/103`).
