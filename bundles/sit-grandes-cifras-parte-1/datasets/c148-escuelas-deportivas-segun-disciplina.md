---
type: Dataset
title: ESCUELAS DEPORTIVAS SEGÚN DISCIPLINA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ESCUELAS DEPORTIVAS POR GESTIÓN SEGÚN DISCIPLINA,
  2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Desarrollo Humano - Dirección de Salud
  y Deportes.'
resource: /nodes/c148-escuelas-deportivas-segun-disciplina/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c148-escuelas-deportivas-segun-disciplina/datapackage.yaml
  title: Contrato Frictionless Data Package de ESCUELAS DEPORTIVAS SEGÚN DISCIPLINA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=148&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=148
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c148-escuelas-deportivas-segun-disciplina/datapackage.yaml
    sha256: 6db2fc64d4a6546d4525c3b92372870a52169978cca25699be1f758b6eb48c2e
  distributions:
  - path: /nodes/c148-escuelas-deportivas-segun-disciplina/data.csv
    sha256: dbe513394e027c29ff702cc75db91b5d52fa136520206cd9794c44cb42e11689
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2021-12-31'
---

# ESCUELAS DEPORTIVAS SEGÚN DISCIPLINA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ESCUELAS DEPORTIVAS POR GESTIÓN SEGÚN DISCIPLINA, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `148` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-06-02T19:58:25.588Z`
- **Registros extraídos:** 300 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c148-escuelas-deportivas-segun-disciplina/datapackage.yaml) y [`data.csv`](../nodes/c148-escuelas-deportivas-segun-disciplina/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota1: Las Escuelas Municipales de Balonmano se implementaron desde la gestión 2011
- Nota2: se implementa la disciplina Ajedrez, Futsal y Futbol A 2024
- Nota3. se considera la disminucion de disciplinas debido a el recorte de presupuesto y mantenimiento de los campos deportivos.

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c148-escuelas-deportivas-segun-disciplina/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=148&o=c`, API `GET cuadro/148`).
