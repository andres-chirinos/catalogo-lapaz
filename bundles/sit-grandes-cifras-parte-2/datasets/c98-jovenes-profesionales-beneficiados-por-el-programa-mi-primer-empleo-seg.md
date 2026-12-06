---
type: Dataset
title: JÓVENES PROFESIONALES BENEFICIADOS POR EL PROGRAMA "MI PRIMER EMPLEO" SEGÚN ÁREA FUNCIONAL DE DESTINO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: JÓVENES PROFESIONALES BENEFICIADOS POR EL PROGRAMA
  "MI PRIMER EMPLEO" SEGÚN ÁREA FUNCIONAL DE DESTINO, 2011 - 2021 (p) ((En número)). Fuente: Secretaria
  Municipal de Desarrollo Humano -Dirección de Atención Social Integral –Instituto de la Juventud.'
resource: /nodes/c98-jovenes-profesionales-beneficiados-por-el-programa-mi-primer-empleo-seg/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c98-jovenes-profesionales-beneficiados-por-el-programa-mi-primer-empleo-seg/datapackage.yaml
  title: Contrato Frictionless Data Package de JÓVENES PROFESIONALES BENEFICIADOS POR EL PROGRAMA "MI
    PRIMER EMPLEO" SEGÚN ÁREA FUNCIONAL DE DESTINO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=98&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=98
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c98-jovenes-profesionales-beneficiados-por-el-programa-mi-primer-empleo-seg/datapackage.yaml
    sha256: 22733722e69768a37c181b0579e1582f579048876eedd6643e2783bce8e59e15
  distributions:
  - path: /nodes/c98-jovenes-profesionales-beneficiados-por-el-programa-mi-primer-empleo-seg/data.csv
    sha256: e9c59ca696d722abc4ce43e037c34cdf20dddb1e30c9a543eb9e8ffa5178a294
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2011-01-01'
      end: '2020-12-31'
---

# JÓVENES PROFESIONALES BENEFICIADOS POR EL PROGRAMA "MI PRIMER EMPLEO" SEGÚN ÁREA FUNCIONAL DE DESTINO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: JÓVENES PROFESIONALES BENEFICIADOS POR EL PROGRAMA "MI PRIMER EMPLEO" SEGÚN ÁREA FUNCIONAL DE DESTINO, 2011 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `98` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral –Instituto de la Juventud
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-10T15:35:43.948Z`
- **Registros extraídos:** 540 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c98-jovenes-profesionales-beneficiados-por-el-programa-mi-primer-empleo-seg/datapackage.yaml) y [`data.csv`](../nodes/c98-jovenes-profesionales-beneficiados-por-el-programa-mi-primer-empleo-seg/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: En 2021 el Programa Mi Primer Empleo dejo de existir
- Nota 2: El programa Mi Primer Empleo ya no se lo ejecuto desde la gestión 2021 debido a que ya no existe el presupuesto y el Ministerio de Trabajo absorbio el proyecto
- Nota 3: Desde la gestión 2021 el programa Mi Primer Empleo y fue absorbido como proyecto por el Ministerio de Trabajo
- (1) Los datos expresados en la tabla incluyen información de jóvenes beneficiados con el Programa ¨Mi Primer Empleo como un Derecho¨ a partir de la gestión 2012
- (2) El año 2020 se suspendió el programa Mi Primer Empleo debido a la imposibilidad de su continuidad durante la pandemia por COVID-19
- s.d.: Sin dato

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c98-jovenes-profesionales-beneficiados-por-el-programa-mi-primer-empleo-seg/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=98&o=c`, API `GET cuadro/98`).
