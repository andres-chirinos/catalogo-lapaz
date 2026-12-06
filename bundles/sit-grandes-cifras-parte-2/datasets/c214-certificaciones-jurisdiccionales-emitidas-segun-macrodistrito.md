---
type: Dataset
title: CERTIFICACIONES JURISDICCIONALES EMITIDAS SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CERTIFICACIONES JURISDICCIONALES EMITIDAS SEGÚN MACRODISTRITOS,
  2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Planificación - Dirección de Desarrollo
  y Administración Territorial.'
resource: /nodes/c214-certificaciones-jurisdiccionales-emitidas-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c214-certificaciones-jurisdiccionales-emitidas-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de CERTIFICACIONES JURISDICCIONALES EMITIDAS SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=214&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=214
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c214-certificaciones-jurisdiccionales-emitidas-segun-macrodistrito/datapackage.yaml
    sha256: 469c79424e79c0e5f9269579c222333fba430fae9bf828e922e890d6f7d64c81
  distributions:
  - path: /nodes/c214-certificaciones-jurisdiccionales-emitidas-segun-macrodistrito/data.csv
    sha256: fc88af9e23a226fae9c6ad208ebe2aefae4603db98565a3a168e6d55d7686442
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CERTIFICACIONES JURISDICCIONALES EMITIDAS SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CERTIFICACIONES JURISDICCIONALES EMITIDAS SEGÚN MACRODISTRITOS, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `214` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Desarrollo y Administración Territorial
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-04-23T19:01:50.100Z`
- **Registros extraídos:** 176 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c214-certificaciones-jurisdiccionales-emitidas-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c214-certificaciones-jurisdiccionales-emitidas-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: A partir de la gestión 2021, la Unidad de Límites pasa a la Dirección Municipal de Gobernabilidad
- Nota 2: A partir de la gestión 2023, la Unidad de Límites pasa a la Secretaría Municipal de Planificación
- Nota 3: Entre las gestiones 2021, 2022 y 2023 se emitió un total de 1.513 Certificados Jurisdiccionales, asimismo se aclara que se consideró a las certificaciones custodiadas en archivo.
- Nota 4: En la gestión 2025 la Unidad de Limites deja de existir y la emisión de los Certificados Jurisdiccionales pasan a cargo de la Unidad de Desarrollo Urbano Territorial

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c214-certificaciones-jurisdiccionales-emitidas-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=214&o=c`, API `GET cuadro/214`).
