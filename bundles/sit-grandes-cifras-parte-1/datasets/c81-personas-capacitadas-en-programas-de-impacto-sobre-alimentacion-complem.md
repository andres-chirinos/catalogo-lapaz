---
type: Dataset
title: PERSONAS CAPACITADAS EN PROGRAMAS DE IMPACTO SOBRE ALIMENTACIÓN COMPLEMENTARIA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PERSONAS CAPACITADAS EN PROGRAMAS DE IMPACTO SOBRE
  ALIMENTACIÓN COMPLEMENTARIA, 2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Desarrollo
  Humano - Dirección de Educación.'
resource: /nodes/c81-personas-capacitadas-en-programas-de-impacto-sobre-alimentacion-complem/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c81-personas-capacitadas-en-programas-de-impacto-sobre-alimentacion-complem/datapackage.yaml
  title: Contrato Frictionless Data Package de PERSONAS CAPACITADAS EN PROGRAMAS DE IMPACTO SOBRE ALIMENTACIÓN
    COMPLEMENTARIA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=81&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=81
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c81-personas-capacitadas-en-programas-de-impacto-sobre-alimentacion-complem/datapackage.yaml
    sha256: 35cda1e1740f6e372a9f7bdcb621874c6cdc222ebf37a2819c6ecf6fd45fc730
  distributions:
  - path: /nodes/c81-personas-capacitadas-en-programas-de-impacto-sobre-alimentacion-complem/data.csv
    sha256: 4d2b17e1e17269c2f197192b08541b072921253a49fe13d309a7696ab7106dbf
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PERSONAS CAPACITADAS EN PROGRAMAS DE IMPACTO SOBRE ALIMENTACIÓN COMPLEMENTARIA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PERSONAS CAPACITADAS EN PROGRAMAS DE IMPACTO SOBRE ALIMENTACIÓN COMPLEMENTARIA, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `81` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Educación
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-10-23T21:27:32.998Z`
- **Registros extraídos:** 120 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c81-personas-capacitadas-en-programas-de-impacto-sobre-alimentacion-complem/datapackage.yaml) y [`data.csv`](../nodes/c81-personas-capacitadas-en-programas-de-impacto-sobre-alimentacion-complem/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Durante la gestión 2017 no se realizó la implementación de este proyecto
- (1) Durante la gestión 2018 se capacitó con la metodología DRAO TRANSFORMACIONAL para mejorar conocimientos, actitudes y prácticas alimentarias de la comunidad escolar
- (2) Durante la gestión 2019 se incrementó actividades en redes sociales y teatro interactivo entre las edades de 8 a 90 años, asimismo el teatro interactivo con personajes de Escuela de Gigantes
- (3) Durante la gestión 2020 el trabajo con la comunidad educativa se migro a redes sociales y otros medios digitales, por motivo de la Emergencia Sanitaria
- (4) Durante la gestión 2021 se trabajó vía Zoom con directores, juntas escolares, profesores y estudiantes, sobre alimentación Sana - Saludable, en el marco de la entrega de la "Canasta Escolar". Asimismo, se aclara que hasta el 31 de diciembre de 2021, la Dirección de Educación dependía de la Secretaría Municipal de Educación y Cultura Ciudadana
- (5) Durante la gestión 2024 se trabajó con la empresa Colgate capacitando a estudiantes de primaria ampliando el número de estudiantes capacitados

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c81-personas-capacitadas-en-programas-de-impacto-sobre-alimentacion-complem/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=81&o=c`, API `GET cuadro/81`).
