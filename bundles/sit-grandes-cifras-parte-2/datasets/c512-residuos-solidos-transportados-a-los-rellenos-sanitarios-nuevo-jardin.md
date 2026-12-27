---
type: Dataset
title: RESIDUOS SÓLIDOS TRANSPORTADOS A LOS RELLENOS SANITARIOS "NUEVO JARDÍN DE ALPACOMA" y SAK´A CHURU
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RESIDUOS SÓLIDOS TRANSPORTADOS A LOS RELLENOS SANITARIOS
  "NUEVO JARDÍN DE ALPACOMA" y SAK´A CHURU, SEGÚN MES, 2010 - 2021 (p) ((En toneladas)). Fuente: Sistema
  de Regulación y Supervisión Municipal.'
resource: /nodes/c512-residuos-solidos-transportados-a-los-rellenos-sanitarios-nuevo-jardin/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c512-residuos-solidos-transportados-a-los-rellenos-sanitarios-nuevo-jardin/datapackage.yaml
  title: Contrato Frictionless Data Package de RESIDUOS SÓLIDOS TRANSPORTADOS A LOS RELLENOS SANITARIOS
    "NUEVO JARDÍN DE ALPACOMA" y SAK´A CHURU
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=512&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=512
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c512-residuos-solidos-transportados-a-los-rellenos-sanitarios-nuevo-jardin/datapackage.yaml
    sha256: 06ea18bebe5e54e4919c2d0ccc6178158cb2f64e3d81ee65f541f9599deee05c
  distributions:
  - path: /nodes/c512-residuos-solidos-transportados-a-los-rellenos-sanitarios-nuevo-jardin/data.csv
    sha256: 234c7c10046315b7ebfc0e782ed10758b4e39fac6aad510736095fff85ecef58
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# RESIDUOS SÓLIDOS TRANSPORTADOS A LOS RELLENOS SANITARIOS "NUEVO JARDÍN DE ALPACOMA" y SAK´A CHURU

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RESIDUOS SÓLIDOS TRANSPORTADOS A LOS RELLENOS SANITARIOS "NUEVO JARDÍN DE ALPACOMA" y SAK´A CHURU, SEGÚN MES, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `512` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Sistema de Regulación y Supervisión Municipal
- **Unidad de medida:** (En toneladas)
- **Última actualización SIT:** `2026-10-14T21:36:17.102Z`
- **Registros extraídos:** 192 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c512-residuos-solidos-transportados-a-los-rellenos-sanitarios-nuevo-jardin/datapackage.yaml) y [`data.csv`](../nodes/c512-residuos-solidos-transportados-a-los-rellenos-sanitarios-nuevo-jardin/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) A partir del 21 de agosto de 2019, los residuos fueron dispuestos en el Relleno Sanitario "Sak'a Churu"

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c512-residuos-solidos-transportados-a-los-rellenos-sanitarios-nuevo-jardin/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=512&o=c`, API `GET cuadro/512`).
