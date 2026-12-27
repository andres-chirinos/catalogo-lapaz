---
type: Dataset
title: GASTOS DE MANTENIMIENTO DEL ZOOLÓGICO SEGÚN MES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: GASTOS DE MANTENIMIENTO DEL ZOOLÓGICO SEGÚN MES,
  2010 - 2021 (p) ((En bolivianos)). Fuente: Bioparque Municipal Vesty Pakos.'
resource: /nodes/c39-gastos-de-mantenimiento-del-zoologico-segun-mes/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c39-gastos-de-mantenimiento-del-zoologico-segun-mes/datapackage.yaml
  title: Contrato Frictionless Data Package de GASTOS DE MANTENIMIENTO DEL ZOOLÓGICO SEGÚN MES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=39&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=39
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c39-gastos-de-mantenimiento-del-zoologico-segun-mes/datapackage.yaml
    sha256: 6d0a305558e95a62a3141746fd0f86d0df7d5dec7d7e8e90dbfdf28da04ea674
  distributions:
  - path: /nodes/c39-gastos-de-mantenimiento-del-zoologico-segun-mes/data.csv
    sha256: 8ad0a6b88466434fd6905791312096f8f482b728b4c33bcf873d86a3f8b404a6
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# GASTOS DE MANTENIMIENTO DEL ZOOLÓGICO SEGÚN MES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: GASTOS DE MANTENIMIENTO DEL ZOOLÓGICO SEGÚN MES, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `39` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Bioparque Municipal Vesty Pakos
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-10-20T18:31:31.171Z`
- **Registros extraídos:** 192 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c39-gastos-de-mantenimiento-del-zoologico-segun-mes/datapackage.yaml) y [`data.csv`](../nodes/c39-gastos-de-mantenimiento-del-zoologico-segun-mes/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: A partir del mes de junio 2015, el Zoológico Municipal Vesty Pakos, pasó a depender de la Dirección de Empresas Entidades y Servicios Públicos
- Nota 2: Para el mes de enero de 2017 el dato no se encuentra disponible debido a cambios de sistema
- Nota 3: En el mes de marzo de 2020 el Ministerio de Medio Ambiente y Aguas otorga la Licencia de Funcionamiento como "Bioparque Municipal Vesty Pakos"
- Nota 4: Para una correcta interpretación de los datos, se aclara que el termino "Mantenimiento" utilizado en la presente tabla comprende la totalidad de los gastos de funcionamiento del Bioparque Municipal Vesty Pakos

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c39-gastos-de-mantenimiento-del-zoologico-segun-mes/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=39&o=c`, API `GET cuadro/39`).
