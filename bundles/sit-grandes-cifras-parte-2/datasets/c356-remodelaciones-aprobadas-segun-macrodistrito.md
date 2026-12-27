---
type: Dataset
title: REMODELACIONES APROBADAS SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: REMODELACIONES APROBADAS SEGÚN MACRODISTRITO, 2010
  - 2021 (1) (p) ((En número)). Fuente: Secretaría Municipal de Planificación - Dirección de Desarrollo
  y Administración Territorial.'
resource: /nodes/c356-remodelaciones-aprobadas-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c356-remodelaciones-aprobadas-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de REMODELACIONES APROBADAS SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=356&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=356
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c356-remodelaciones-aprobadas-segun-macrodistrito/datapackage.yaml
    sha256: 2203262ab7a4242d51ddd388c024b9b2561543b2543b91fa7c413c9a404666b4
  distributions:
  - path: /nodes/c356-remodelaciones-aprobadas-segun-macrodistrito/data.csv
    sha256: 0365ca93aae1ee070808496027337ad1ebd7042864565018fecde04f7077dcea
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# REMODELACIONES APROBADAS SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: REMODELACIONES APROBADAS SEGÚN MACRODISTRITO, 2010 - 2021 (1) (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `356` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Desarrollo y Administración Territorial
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-04-06T14:44:13.415Z`
- **Registros extraídos:** 120 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c356-remodelaciones-aprobadas-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c356-remodelaciones-aprobadas-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: La información, corresponde a planimetrías que fueron procesadas en el Proyecto de Saneamiento Técnico Legal de Asentamientos Humanos PSA
- (1) De las 8 planimetrías aprobadas en la gestión 2015, 5 corresponden a aprobaciones en el marco de la Ley 104, misma que fue promulgada en el periodo de transición por el Alcalde Rocha
- PSA: Proyecto de Saneamiento Técnico Legal de Asentamientos Humanos

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c356-remodelaciones-aprobadas-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=356&o=c`, API `GET cuadro/356`).
