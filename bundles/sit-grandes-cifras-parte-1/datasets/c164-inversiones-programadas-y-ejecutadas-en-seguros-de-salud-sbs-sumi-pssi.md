---
type: Dataset
title: INVERSIONES PROGRAMADAS Y EJECUTADAS EN SEGUROS DE SALUD, SBS, SUMI, PSSI Y SSPAM
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIONES PROGRAMADAS Y EJECUTADAS EN SEGUROS DE
  SALUD, SBS, SUMI, PSSI Y SSPAM, 2010 - 2021 (p) ((En bolivianos)). Fuente: Secretaría Municipal de Desarrollo
  Humano - Dirección de Salud y Deportes.'
resource: /nodes/c164-inversiones-programadas-y-ejecutadas-en-seguros-de-salud-sbs-sumi-pssi/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c164-inversiones-programadas-y-ejecutadas-en-seguros-de-salud-sbs-sumi-pssi/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIONES PROGRAMADAS Y EJECUTADAS EN SEGUROS DE SALUD,
    SBS, SUMI, PSSI Y SSPAM
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=164&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=164
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c164-inversiones-programadas-y-ejecutadas-en-seguros-de-salud-sbs-sumi-pssi/datapackage.yaml
    sha256: 9fb3de579ccf92fb14d1d963cc5ec8f49ee4f88aced89a0567e07c759588c8ab
  distributions:
  - path: /nodes/c164-inversiones-programadas-y-ejecutadas-en-seguros-de-salud-sbs-sumi-pssi/data.csv
    sha256: cff73332d03074793cb836354c9c523adb0589c60579886414e0239c491e5a4a
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INVERSIONES PROGRAMADAS Y EJECUTADAS EN SEGUROS DE SALUD, SBS, SUMI, PSSI Y SSPAM

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIONES PROGRAMADAS Y EJECUTADAS EN SEGUROS DE SALUD, SBS, SUMI, PSSI Y SSPAM, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `164` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-06-02T20:10:42.089Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c164-inversiones-programadas-y-ejecutadas-en-seguros-de-salud-sbs-sumi-pssi/datapackage.yaml) y [`data.csv`](../nodes/c164-inversiones-programadas-y-ejecutadas-en-seguros-de-salud-sbs-sumi-pssi/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: A diferencia a lo que establecía la ley n°475 donde el desembolso era por prestación otorgada en la ley n° 1152 se estable que se asignara presupuesto a los establecimientos de salud de primer y segundo nivel de atención, de acuerdo al artículo 10 (fondos de los gobiernos autónomos municipales e indígena originario campesino). Parágrafo: vi. El presupuesto para establecimientos de salud de primer nivel de atención, se realizará con base a criterios poblacionales, de accesibilidad y cobertura de servicios promocionales y preventivos y en la programación de servicios curativos, según reglamentación específica emanada por el ministerio de salud y parágrafo vii. El presupuesto para establecimientos de salud de segundo nivel de atención, se realizará con base en la programación de servicios curativos enmarcados en los productos en salud definidos por el ministerio de salud En cumplimiento a la normativa mencionada la dirección de salud asigno presupuesto a los establecimientos de salud del primer nivel de atención y la secretaria municipal de finanzas a los hospitales de segundo nivel
- SBS: Seguro Básico de Salud
- SUMI: Seguro Universal Materno Infantil
- SSPAM: Seguro de Salud Para el Adulto Mayor
- PSSI: Prestaciones de Servicios de Salud Integral
- SUS: Sistema Único de Salud

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c164-inversiones-programadas-y-ejecutadas-en-seguros-de-salud-sbs-sumi-pssi/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=164&o=c`, API `GET cuadro/164`).
