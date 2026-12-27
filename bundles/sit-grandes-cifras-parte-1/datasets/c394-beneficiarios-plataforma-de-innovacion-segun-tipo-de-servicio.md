---
type: Dataset
title: BENEFICIARIOS PLATAFORMA DE INNOVACIÓN SEGÚN TIPO DE SERVICIO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: BENEFICIARIOS PLATAFORMA DE INNOVACIÓN SEGÚN TIPO
  DE SERVICIO, 2010 - 2021 (p) ((En número de personas y número de servicios)). Fuente: Secretaría Ejecutiva
  Municipal - Dirección de Actividades Económicas, Promoción de Inversiones y Turismo.'
resource: /nodes/c394-beneficiarios-plataforma-de-innovacion-segun-tipo-de-servicio/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c394-beneficiarios-plataforma-de-innovacion-segun-tipo-de-servicio/datapackage.yaml
  title: Contrato Frictionless Data Package de BENEFICIARIOS PLATAFORMA DE INNOVACIÓN SEGÚN TIPO DE SERVICIO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=394&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=394
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c394-beneficiarios-plataforma-de-innovacion-segun-tipo-de-servicio/datapackage.yaml
    sha256: 9a35a3db4b79d9485e0a24c38f7a6c8ad4c6f99b4a679bedacfc66d73899a063
  distributions:
  - path: /nodes/c394-beneficiarios-plataforma-de-innovacion-segun-tipo-de-servicio/data.csv
    sha256: dff0516d21f935ec9ff967f8785167fdbda5a9203ceb1d0bfde7172ad184a91b
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# BENEFICIARIOS PLATAFORMA DE INNOVACIÓN SEGÚN TIPO DE SERVICIO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: BENEFICIARIOS PLATAFORMA DE INNOVACIÓN SEGÚN TIPO DE SERVICIO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `394` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Ejecutiva Municipal - Dirección de Actividades Económicas, Promoción de Inversiones y Turismo
- **Unidad de medida:** (En número de personas y número de servicios)
- **Última actualización SIT:** `2026-09-07T19:55:45.424Z`
- **Registros extraídos:** 832 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c394-beneficiarios-plataforma-de-innovacion-segun-tipo-de-servicio/datapackage.yaml) y [`data.csv`](../nodes/c394-beneficiarios-plataforma-de-innovacion-segun-tipo-de-servicio/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: El Programa de Innovación nació con el objetivo de contribuir y promover una estrategia de desarrollo de los actores productivos basada en una cultura empresarial innovadora, fue financiado de 2014 a 2017 por la Unión Europea. Desde 2017 los servicios de los CITES de joyería, cerámica y servicios de innovación conforman la plataforma de Innovación
- Nota 2: El CITE de Joyería comenzó a operar desde el mes de julio de 2013
- Nota 3: A partir de la gestión 2017 el CITE de Cerámica cuenta con el servicio de alquiler de maquinaria/equipo de producción y la venta de insumos de producción de cerámica (arcilla)
- Nota 4: A partir de la gestión 2022 se integra el programa "LA PAZ TEC", el mismo que reporta 327 participantes de webinars y cursos de capacitación y 2556 participantes en la gestión 2023, resultado de eventos y mayores cursos, seminarios y webinars implementados en esta àrea.
- (1) Servicios referidos al alquiler de aula de capacitación y/o ambiente para capacitación o asesoramiento en joyería y/o cerámica
- CITE: Centro de Innovación Tecnológica

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c394-beneficiarios-plataforma-de-innovacion-segun-tipo-de-servicio/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=394&o=c`, API `GET cuadro/394`).
