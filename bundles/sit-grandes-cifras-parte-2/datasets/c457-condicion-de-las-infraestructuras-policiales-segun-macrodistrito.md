---
type: Dataset
title: CONDICIÓN DE LAS INFRAESTRUCTURAS POLICIALES SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CONDICIÓN DE LA INFRAESTRUCTURAS POLICIALES SEGÚN
  MACRODISTRITO, 2010 - 2021 (p) ((En número de instalaciones policiales)). Fuente: Secretaría Municipal
  de Movilidad y Seguridad Ciudadana - Dirección de Seguridad Ciudadana - Unidad de Prevención Situacional.'
resource: /nodes/c457-condicion-de-las-infraestructuras-policiales-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c457-condicion-de-las-infraestructuras-policiales-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de CONDICIÓN DE LAS INFRAESTRUCTURAS POLICIALES SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=457&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=457
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c457-condicion-de-las-infraestructuras-policiales-segun-macrodistrito/datapackage.yaml
    sha256: 54f77efd7fa12ae36c15f10df5c594edc1af9519112d71ff12c455db68cdea72
  distributions:
  - path: /nodes/c457-condicion-de-las-infraestructuras-policiales-segun-macrodistrito/data.csv
    sha256: 1d4c8e944ed0b7c23925dda84b55b49d588a1ba6d0ba394723376552294eebcc
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CONDICIÓN DE LAS INFRAESTRUCTURAS POLICIALES SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CONDICIÓN DE LA INFRAESTRUCTURAS POLICIALES SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `457` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Movilidad y Seguridad Ciudadana - Dirección de Seguridad Ciudadana - Unidad de Prevención Situacional
- **Unidad de medida:** (En número de instalaciones policiales)
- **Última actualización SIT:** `2026-11-16T21:58:32.014Z`
- **Registros extraídos:** 512 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c457-condicion-de-las-infraestructuras-policiales-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c457-condicion-de-las-infraestructuras-policiales-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Para el año 2024 y 2025 las condición de las infraestructuras policiales según macrodistrito se mantienen sin variación, conforme a las inspecciones realizadas, sin registrar cambios significativos en la condición de las infraestructuras policiales.
- (1) En la gestión 2019 en el mes de noviembre tras los conflictos sociales se siniestraron 12 infraestructuras policiales según el siguiente detalle: EPI Chasquipampa, Módulo Policial Rosales, Módulo Policía Achumani, Módulo Policial Litoral, Módulo Policial Zoológico, Módulo Policial Mallasilla, Módulo Policial Pampahasi, Módulo Policial Munaypata, EPI Portada, Módulo Policial Trébol, Módulo Policial 6 de Agosto y Módulo Policial Avaroa

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c457-condicion-de-las-infraestructuras-policiales-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=457&o=c`, API `GET cuadro/457`).
