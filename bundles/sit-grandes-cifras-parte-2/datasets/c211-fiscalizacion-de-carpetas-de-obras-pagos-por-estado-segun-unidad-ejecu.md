---
type: Dataset
title: FISCALIZACIÓN DE CARPETAS DE OBRAS (PAGOS) POR ESTADO, SEGÚN UNIDAD EJECUTORA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: FISCALIZACIÓN DE CARPETAS DE OBRAS (PAGOS) POR ESTADO,
  SEGÚN UNIDAD EJECUTORA, 2011 - 2021 (p) ((En número de carpetas)). Fuente: Secretaría Municipal de Infraestructura
  Pública - Dirección de Fiscalización de Obras.'
resource: /nodes/c211-fiscalizacion-de-carpetas-de-obras-pagos-por-estado-segun-unidad-ejecu/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c211-fiscalizacion-de-carpetas-de-obras-pagos-por-estado-segun-unidad-ejecu/datapackage.yaml
  title: Contrato Frictionless Data Package de FISCALIZACIÓN DE CARPETAS DE OBRAS (PAGOS) POR ESTADO,
    SEGÚN UNIDAD EJECUTORA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=211&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=211
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c211-fiscalizacion-de-carpetas-de-obras-pagos-por-estado-segun-unidad-ejecu/datapackage.yaml
    sha256: 4653fea0c31773b0b92caad3e492090124a810d953d354ae4b2594760ea8f4ba
  distributions:
  - path: /nodes/c211-fiscalizacion-de-carpetas-de-obras-pagos-por-estado-segun-unidad-ejecu/data.csv
    sha256: 7cea53a1d156dfe95f1116abc2a338b35094fa7fc0f15bd8a57528874e890f6f
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2011-01-01'
      end: '2025-12-31'
---

# FISCALIZACIÓN DE CARPETAS DE OBRAS (PAGOS) POR ESTADO, SEGÚN UNIDAD EJECUTORA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: FISCALIZACIÓN DE CARPETAS DE OBRAS (PAGOS) POR ESTADO, SEGÚN UNIDAD EJECUTORA, 2011 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `211` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Infraestructura Pública - Dirección de Fiscalización de Obras
- **Unidad de medida:** (En número de carpetas)
- **Última actualización SIT:** `2026-09-14T20:52:56.366Z`
- **Registros extraídos:** 1125 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c211-fiscalizacion-de-carpetas-de-obras-pagos-por-estado-segun-unidad-ejecu/datapackage.yaml) y [`data.csv`](../nodes/c211-fiscalizacion-de-carpetas-de-obras-pagos-por-estado-segun-unidad-ejecu/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Las casillas en blanco indica que la Unidad Ejecutora ya no existe o cambió de nombre o no tuvo obras Fiscalizadas por la Dirección de Fiscalización de Obras (DFO) de la Secretaría Municipal de Infraestructura Pública (SMIP)
- (1) A partir de la Gestión 2022, la Secretaria Municipal de Educación y Cultura Ciudadana cambia de nombre a Secretaria Municipal de Educación y Desarrollo Social y para la gestión 2025 cambia a Secretaría Municipal de Desarrollo Humano
- (2) A partir de la Gestión 2023, el Programa Barrios de Verdad y Mil Colores cambia de nombre a Agencia por el Bien Común y a partir de la gestión 2025 la Agencia por el Bien Común (ABC) se fusiona a la estructura de la Secretaría Municipal de Infraestructura Pública (SMIP) incorporando dentro sus funciones las que correspondían a la ABC
- Nota 2: Para la gestión 2024 se estableció que las subalcaldías desarrollarían labores de fiscalización a través de su personal técnico, razón por la cual se decremento significativamente las labores de fiscalización a través de la Secretaría Municipal de Infraestructura Pública - Dirección de Fiscalización de Obras
- MD: Macrodistrito
- (3) Dirección General del Sistema Integrado de Transporte cambió su denominación por DIRECCIÓN DE PLANIFICACIÓN INTEGRAL DE LA MOVILIDAD

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c211-fiscalizacion-de-carpetas-de-obras-pagos-por-estado-segun-unidad-ejecu/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=211&o=c`, API `GET cuadro/211`).
