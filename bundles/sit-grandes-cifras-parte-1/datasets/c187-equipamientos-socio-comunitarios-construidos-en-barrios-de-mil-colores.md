---
type: Dataset
title: EQUIPAMIENTOS SOCIO-COMUNITARIOS CONSTRUIDOS EN BARRIOS DE MIL COLORES, SEGÚN NÚMERO DE PLANTAS
  (1)
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CASAS COMUNALES CONSTRUIDAS POR EL PROGRAMA BARRIOS
  DE VERDAD Y DE MIL COLORES (1), SEGÚN NÚMERO DE PLANTAS, 2006 - 2021 (p) ((En número)). Fuente: Secretaría
  Municipal de Infraestructura Pública.'
resource: /nodes/c187-equipamientos-socio-comunitarios-construidos-en-barrios-de-mil-colores/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c187-equipamientos-socio-comunitarios-construidos-en-barrios-de-mil-colores/datapackage.yaml
  title: Contrato Frictionless Data Package de EQUIPAMIENTOS SOCIO-COMUNITARIOS CONSTRUIDOS EN BARRIOS
    DE MIL COLORES, SEGÚN NÚMERO DE PLANTAS (1)
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=187&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=187
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c187-equipamientos-socio-comunitarios-construidos-en-barrios-de-mil-colores/datapackage.yaml
    sha256: 2470dda41d8d62c40ecd34c17c64f96398eb4a975b0d92878989e9396cf9da19
  distributions:
  - path: /nodes/c187-equipamientos-socio-comunitarios-construidos-en-barrios-de-mil-colores/data.csv
    sha256: 2468405bab0f14734d93ce929a998000b56ddf22bb70e6f20c457451ecc07d80
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2006-01-01'
      end: '2021-12-31'
---

# EQUIPAMIENTOS SOCIO-COMUNITARIOS CONSTRUIDOS EN BARRIOS DE MIL COLORES, SEGÚN NÚMERO DE PLANTAS (1)

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CASAS COMUNALES CONSTRUIDAS POR EL PROGRAMA BARRIOS DE VERDAD Y DE MIL COLORES (1), SEGÚN NÚMERO DE PLANTAS, 2006 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `187` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Infraestructura Pública
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-11-09T21:38:36.923Z`
- **Registros extraídos:** 104 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c187-equipamientos-socio-comunitarios-construidos-en-barrios-de-mil-colores/datapackage.yaml) y [`data.csv`](../nodes/c187-equipamientos-socio-comunitarios-construidos-en-barrios-de-mil-colores/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: A partir de la gestión 2025 la Agencia por el Bien Común se incorpora a la estructura organizacional de la Secretaría Municipal de Infraestructura Pública, integrándose sus funciones a las competencias de dicha Secretaría
- Nota 2: Si bien en la gestión 2024 se entregó un barrio de Mil Colores (3 de Mayo), este no cuenta con infraestructura sociocomunitaria puesto que los vecinos priorizaron el sector para la construcción de un Centro de Salud
- (1) El Programa Barrios de Verdad y de Mil Colores inició las intervenciones a partir del 2005
- (2) San Juan de Tembladerani considera tres barrios
- (3) Barrios mancomunados
- (4) Barrio donde se realizó solo la refacción de la casa comunal
- (5) Esta infraestructura sociocomunitaria corresponde a un centro infantil

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c187-equipamientos-socio-comunitarios-construidos-en-barrios-de-mil-colores/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=187&o=c`, API `GET cuadro/187`).
