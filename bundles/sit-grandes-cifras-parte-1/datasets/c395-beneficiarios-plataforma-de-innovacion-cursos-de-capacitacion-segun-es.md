---
type: Dataset
title: BENEFICIARIOS PLATAFORMA DE INNOVACIÓN - CURSOS DE CAPACITACIÓN SEGÚN ESPECIALIDAD Y SEXO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: BENEFICIARIOS PLATAFORMA DE INNOVACIÓN - CURSOS DE
  CAPACITACIÓN SEGÚN ESPECIALIDAD Y SEXO, 2010 - 2021 (p) ((En número de personas y número de servicios)).
  Fuente: Secretaría Ejecutiva Municipal - Dirección de Actividades Económicas, Promoción de Inversiones
  y Turismo.'
resource: /nodes/c395-beneficiarios-plataforma-de-innovacion-cursos-de-capacitacion-segun-es/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c395-beneficiarios-plataforma-de-innovacion-cursos-de-capacitacion-segun-es/datapackage.yaml
  title: Contrato Frictionless Data Package de BENEFICIARIOS PLATAFORMA DE INNOVACIÓN - CURSOS DE CAPACITACIÓN
    SEGÚN ESPECIALIDAD Y SEXO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=395&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=395
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c395-beneficiarios-plataforma-de-innovacion-cursos-de-capacitacion-segun-es/datapackage.yaml
    sha256: 267373f8ceb9459b7f45e45b4a09ba8159daf8459d4bca98b068ed2b183ea593
  distributions:
  - path: /nodes/c395-beneficiarios-plataforma-de-innovacion-cursos-de-capacitacion-segun-es/data.csv
    sha256: 85f073b313b4a7315cace7fda9ef52e6d38c7ec7613ec71c2b14580b2ae7593d
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# BENEFICIARIOS PLATAFORMA DE INNOVACIÓN - CURSOS DE CAPACITACIÓN SEGÚN ESPECIALIDAD Y SEXO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: BENEFICIARIOS PLATAFORMA DE INNOVACIÓN - CURSOS DE CAPACITACIÓN SEGÚN ESPECIALIDAD Y SEXO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `395` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Ejecutiva Municipal - Dirección de Actividades Económicas, Promoción de Inversiones y Turismo
- **Unidad de medida:** (En número de personas y número de servicios)
- **Última actualización SIT:** `2026-09-07T19:55:05.061Z`
- **Registros extraídos:** 96 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c395-beneficiarios-plataforma-de-innovacion-cursos-de-capacitacion-segun-es/datapackage.yaml) y [`data.csv`](../nodes/c395-beneficiarios-plataforma-de-innovacion-cursos-de-capacitacion-segun-es/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: El Programa de Innovación nació con el objetivo de contribuir y promover una estrategia de desarrollo de los actores productivos basada en una cultura empresarial innovadora, fue financiado de 2014 a 2017 por la Unión Europea. Desde 2017 los servicios de los CITES de joyería, cerámica y servicios de innovación conforman la plataforma de Innovación
- Nota 2: El CITE de Joyería comenzó a operar desde el mes de julio de 2013
- (1) Taller de cerámica básica dirigida a los funcionarios del GAMLP impartidos los días sábados
- (2) Cerámica básica dirigido a los adultos mayores de la Universidad del Adulto Mayor de la Alcaldía (UAMA)
- CITES: Centro de Innovación Tecnológica

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c395-beneficiarios-plataforma-de-innovacion-cursos-de-capacitacion-segun-es/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=395&o=c`, API `GET cuadro/395`).
