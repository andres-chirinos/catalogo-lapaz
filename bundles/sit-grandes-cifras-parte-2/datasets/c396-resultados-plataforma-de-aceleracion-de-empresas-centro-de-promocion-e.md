---
type: Dataset
title: RESULTADOS PLATAFORMA DE ACELERACIÓN DE EMPRESAS - CENTRO DE PROMOCIÓN ECONÓMICA "PEDRO DOMINGO
  MURILLO"
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RESULTADOS PLATAFORMA DE ACELERACIÓN DE EMPRESAS
  - CENTRO DE PROMOCIÓN ECONÓMICA "PEDRO DOMINGO MURILLO" SEGÚN ACTIVIDAD, 2010 - 2021 (p) ((En número
  y bolivianos)). Fuente: Secretaría Ejecutiva Municipal - Dirección de Actividades Económicas, Promoción
  de Inversiones y Turismo.'
resource: /nodes/c396-resultados-plataforma-de-aceleracion-de-empresas-centro-de-promocion-e/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c396-resultados-plataforma-de-aceleracion-de-empresas-centro-de-promocion-e/datapackage.yaml
  title: Contrato Frictionless Data Package de RESULTADOS PLATAFORMA DE ACELERACIÓN DE EMPRESAS - CENTRO
    DE PROMOCIÓN ECONÓMICA "PEDRO DOMINGO MURILLO"
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=396&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=396
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c396-resultados-plataforma-de-aceleracion-de-empresas-centro-de-promocion-e/datapackage.yaml
    sha256: 3ec0993721bc7afe95f581f97cc8aedfd87221b9546f3ca3a13b1811e5decde2
  distributions:
  - path: /nodes/c396-resultados-plataforma-de-aceleracion-de-empresas-centro-de-promocion-e/data.csv
    sha256: e10b14f90649a96855a68302bf859c5d2891b4da83f989fdbb5c26e00620602c
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# RESULTADOS PLATAFORMA DE ACELERACIÓN DE EMPRESAS - CENTRO DE PROMOCIÓN ECONÓMICA "PEDRO DOMINGO MURILLO"

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RESULTADOS PLATAFORMA DE ACELERACIÓN DE EMPRESAS - CENTRO DE PROMOCIÓN ECONÓMICA "PEDRO DOMINGO MURILLO" SEGÚN ACTIVIDAD, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `396` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Ejecutiva Municipal - Dirección de Actividades Económicas, Promoción de Inversiones y Turismo
- **Unidad de medida:** (En número y bolivianos)
- **Última actualización SIT:** `2026-09-07T19:54:13.036Z`
- **Registros extraídos:** 304 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c396-resultados-plataforma-de-aceleracion-de-empresas-centro-de-promocion-e/datapackage.yaml) y [`data.csv`](../nodes/c396-resultados-plataforma-de-aceleracion-de-empresas-centro-de-promocion-e/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: En la gestión 2010 el Centro de Promoción Económica Pedro Domingo Murillo inicio operaciones.
- (1) Se modifica estas variables por actualización de la actividad
- (2) En 2014, se tomó la decisión de unir la actividad al programa de Fomento y Apoyo a Iniciativas Privadas de Promoción Comercial, en 2017 se coordinó la participación de cuatro agrupaciones en la FIPAZ
- (3) Los años 2013, 2015 y 2016 no se realizaron las Ruedas de Negocios ya que no se contaba con recursos para la ejecución de la misma, la gestión 2022 se organizó el show room de productos ecológicos
- CPEM: Centro de Promoción Económica Pedro Domingo Murillo
- MyPE: Mediana y pequeña empresa

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c396-resultados-plataforma-de-aceleracion-de-empresas-centro-de-promocion-e/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=396&o=c`, API `GET cuadro/396`).
