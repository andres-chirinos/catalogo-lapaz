---
type: Dataset
title: SERVICIOS BÁSICOS DISPONIBLES EN LAS ESTACIONES INTEGRALES Y MÓDULOS POLICIALES POR TIPO DE SERVICIO
  SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: SERVICIOS BÁSICOS DISPONIBLES EN LAS ESTACIONES INTEGRALES
  Y MÓDULOS POLICIALES POR TIPO DE SERVICIO SEGÚN MACRODISTRITO, 2010 - 2021 (p) ((En número de conexiones)).
  Fuente: Secretaría Municipal de Movilidad y Seguridad Ciudadana - Dirección de Seguridad Ciudadana -
  Unidad de Prevención Situacional.'
resource: /nodes/c459-servicios-basicos-disponibles-en-las-estaciones-integrales-y-modulos-p/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c459-servicios-basicos-disponibles-en-las-estaciones-integrales-y-modulos-p/datapackage.yaml
  title: Contrato Frictionless Data Package de SERVICIOS BÁSICOS DISPONIBLES EN LAS ESTACIONES INTEGRALES
    Y MÓDULOS POLICIALES POR TIPO DE SERVICIO SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=459&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=459
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c459-servicios-basicos-disponibles-en-las-estaciones-integrales-y-modulos-p/datapackage.yaml
    sha256: 5295238a94bc9908c3d13a49102885c6fafa3bbfd16168d8720068c2326c72fa
  distributions:
  - path: /nodes/c459-servicios-basicos-disponibles-en-las-estaciones-integrales-y-modulos-p/data.csv
    sha256: 5bc039ecc13d1940ddeead136d1c9da5e2fb16b155117984381f0a45cc1500c8
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# SERVICIOS BÁSICOS DISPONIBLES EN LAS ESTACIONES INTEGRALES Y MÓDULOS POLICIALES POR TIPO DE SERVICIO SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: SERVICIOS BÁSICOS DISPONIBLES EN LAS ESTACIONES INTEGRALES Y MÓDULOS POLICIALES POR TIPO DE SERVICIO SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `459` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Movilidad y Seguridad Ciudadana - Dirección de Seguridad Ciudadana - Unidad de Prevención Situacional
- **Unidad de medida:** (En número de conexiones)
- **Última actualización SIT:** `2026-04-29T18:42:27.188Z`
- **Registros extraídos:** 640 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c459-servicios-basicos-disponibles-en-las-estaciones-integrales-y-modulos-p/datapackage.yaml) y [`data.csv`](../nodes/c459-servicios-basicos-disponibles-en-las-estaciones-integrales-y-modulos-p/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: El servicio de líneas telefónicas gratuitas por parte de la empresa VIVA, gestionadas por el GAMLP mediante la SMSC a favor de la Policía Boliviana en la gestión 2014, fue retirado debido a ajustes administrativos de la Fundación VIVA. Asimismo a requerimiento del Comando Departamental de la Policía de La Paz, el servicio de Internet en los módulos policiales fue retirado, para invertir esos recursos en otros proyectos. En la gestión 2015, la Policía Boliviana suscribió el convenio a nivel nacional con la Fundación VIVA.

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c459-servicios-basicos-disponibles-en-las-estaciones-integrales-y-modulos-p/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=459&o=c`, API `GET cuadro/459`).
