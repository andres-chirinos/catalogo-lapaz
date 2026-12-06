---
type: Dataset
title: CASOS ATENDIDOS A PERSONAS DE ESCASOS RECURSOS EN APOYO SOCIAL SEGÚN MACRODISTRITO Y GÉNERO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CASOS ATENDIDOS A PERSONAS DE ESCASOS RECURSOS EN
  APOYO SOCIAL SEGÚN MACRODISTRITO Y GÉNERO, 2011 - 2021 (p) ((En número casos)). Fuente: Secretaria Municipal
  de Desarrollo Humano -Dirección de Atención Social Integral -Unidad de Defensoría Municipal.'
resource: /nodes/c92-casos-atendidos-a-personas-de-escasos-recursos-en-apoyo-social-segun-ma/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c92-casos-atendidos-a-personas-de-escasos-recursos-en-apoyo-social-segun-ma/datapackage.yaml
  title: Contrato Frictionless Data Package de CASOS ATENDIDOS A PERSONAS DE ESCASOS RECURSOS EN APOYO
    SOCIAL SEGÚN MACRODISTRITO Y GÉNERO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=92&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=92
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c92-casos-atendidos-a-personas-de-escasos-recursos-en-apoyo-social-segun-ma/datapackage.yaml
    sha256: d7b80b7af4f854291d714aed1ded1e058c56ea462be681ef49820a497fd9af49
  distributions:
  - path: /nodes/c92-casos-atendidos-a-personas-de-escasos-recursos-en-apoyo-social-segun-ma/data.csv
    sha256: 99a366200803c6dde2d7035f376466669061b3f5c1a58737a2d58160e1cfc5e8
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2011-01-01'
      end: '2025-12-31'
---

# CASOS ATENDIDOS A PERSONAS DE ESCASOS RECURSOS EN APOYO SOCIAL SEGÚN MACRODISTRITO Y GÉNERO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CASOS ATENDIDOS A PERSONAS DE ESCASOS RECURSOS EN APOYO SOCIAL SEGÚN MACRODISTRITO Y GÉNERO, 2011 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `92` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral -Unidad de Defensoría Municipal
- **Unidad de medida:** (En número casos)
- **Última actualización SIT:** `2026-09-10T19:22:57.656Z`
- **Registros extraídos:** 450 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c92-casos-atendidos-a-personas-de-escasos-recursos-en-apoyo-social-segun-ma/datapackage.yaml) y [`data.csv`](../nodes/c92-casos-atendidos-a-personas-de-escasos-recursos-en-apoyo-social-segun-ma/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Se atiende a las personas en el área social, apoyo psicológico, orientación legal, entre otros
- Nota 2: A partir de la gestión 2015 para mejor la calidad de información estadística, se desagregó también el Macrodistrito de Mallasa y "Otros" provenientes de personas de la Ciudad de El Alto, Provincias y otros Departamentos

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c92-casos-atendidos-a-personas-de-escasos-recursos-en-apoyo-social-segun-ma/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=92&o=c`, API `GET cuadro/92`).
