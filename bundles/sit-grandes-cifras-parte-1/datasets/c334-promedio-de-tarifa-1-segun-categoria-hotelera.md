---
type: Dataset
title: PROMEDIO DE TARIFA (1) SEGÚN CATEGORÍA HOTELERA
description: 'BOLIVIA: PROMEDIO DE TARIFA (1) SEGÚN CATEGORÍA HOTELERA, 2010 - 2021 (p) ((En dólares americanos)).
  Fuente: Instituto Nacional de Estadística - Viceministerio de Turismo - Políticas y Estrategias Turísticas.'
resource: /nodes/c334-promedio-de-tarifa-1-segun-categoria-hotelera/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c334-promedio-de-tarifa-1-segun-categoria-hotelera/datapackage.yaml
  title: Contrato Frictionless Data Package de PROMEDIO DE TARIFA (1) SEGÚN CATEGORÍA HOTELERA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=334&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=334
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c334-promedio-de-tarifa-1-segun-categoria-hotelera/datapackage.yaml
    sha256: 0d4e09a4ff285298069521cdf22e8a4b4322150dfe9a6ce4e4675d088659cd00
  distributions:
  - path: /nodes/c334-promedio-de-tarifa-1-segun-categoria-hotelera/data.csv
    sha256: 78a0588ed955a0262ad5506a062b2c9d00d58ee0820315cb2111eb58922e6d6a
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PROMEDIO DE TARIFA (1) SEGÚN CATEGORÍA HOTELERA

BOLIVIA: PROMEDIO DE TARIFA (1) SEGÚN CATEGORÍA HOTELERA, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `334` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Instituto Nacional de Estadística - Viceministerio de Turismo - Políticas y Estrategias Turísticas
- **Unidad de medida:** (En dólares americanos)
- **Última actualización SIT:** `2026-11-17T14:58:31.962Z`
- **Registros extraídos:** 256 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c334-promedio-de-tarifa-1-segun-categoria-hotelera/datapackage.yaml) y [`data.csv`](../nodes/c334-promedio-de-tarifa-1-segun-categoria-hotelera/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Corresponde a tarifas en establecimientos de hospedaje ubicados en ciudades capitales y El Alto
- (2) Por recategorización antes Posadas
- s.d.: Sin dato
- Nota: Para la gestión 2023 no se reporta la categoría de 4 estrellas en Residencial/Hostales

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c334-promedio-de-tarifa-1-segun-categoria-hotelera/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=334&o=c`, API `GET cuadro/334`).
