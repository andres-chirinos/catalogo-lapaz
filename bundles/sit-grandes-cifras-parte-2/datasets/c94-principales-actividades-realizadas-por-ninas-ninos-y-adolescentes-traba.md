---
type: Dataset
title: PRINCIPALES ACTIVIDADES REALIZADAS POR NIÑAS, NIÑOS Y ADOLESCENTES TRABAJADORES DEL MUNICIPIO DE
  LA PAZ
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PRINCIPALES ACTIVIDADES REALIZADAS POR NIÑAS, NIÑOS
  Y ADOLESCENTES TRABAJADORES DEL MUNICIPIO DE LA PAZ, 2011 - 2021 (p) ((En número)). Fuente: Secretaria
  Municipal de Desarrollo Humano -Dirección de Atención Social Integral -Unidad de Defensoría Municipal.'
resource: /nodes/c94-principales-actividades-realizadas-por-ninas-ninos-y-adolescentes-traba/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c94-principales-actividades-realizadas-por-ninas-ninos-y-adolescentes-traba/datapackage.yaml
  title: Contrato Frictionless Data Package de PRINCIPALES ACTIVIDADES REALIZADAS POR NIÑAS, NIÑOS Y ADOLESCENTES
    TRABAJADORES DEL MUNICIPIO DE LA PAZ
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=94&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=94
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c94-principales-actividades-realizadas-por-ninas-ninos-y-adolescentes-traba/datapackage.yaml
    sha256: a1c94c718317157ca1e195f3ebac0368775fbca48a818054fef80980465e61f5
  distributions:
  - path: /nodes/c94-principales-actividades-realizadas-por-ninas-ninos-y-adolescentes-traba/data.csv
    sha256: bc49313ef1e3299603e85ab352e0da949a2d9bd52bfdc1f7958f411ff0a11fab
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2011-01-01'
      end: '2025-12-31'
---

# PRINCIPALES ACTIVIDADES REALIZADAS POR NIÑAS, NIÑOS Y ADOLESCENTES TRABAJADORES DEL MUNICIPIO DE LA PAZ

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PRINCIPALES ACTIVIDADES REALIZADAS POR NIÑAS, NIÑOS Y ADOLESCENTES TRABAJADORES DEL MUNICIPIO DE LA PAZ, 2011 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `94` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral -Unidad de Defensoría Municipal
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-11-13T15:52:18.594Z`
- **Registros extraídos:** 1305 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c94-principales-actividades-realizadas-por-ninas-ninos-y-adolescentes-traba/datapackage.yaml) y [`data.csv`](../nodes/c94-principales-actividades-realizadas-por-ninas-ninos-y-adolescentes-traba/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: El programa está dirigido a niñas, niños y adolescentes (desde los 6 años hasta los 17) dedicados a alguna actividad laboral cuyo lugar de trabajo sea la calle o algún negocio privado, este programa promueve el desarrollo social y el ejercicio de los derechos de las niñas, niños y adolescentes trabajadores, el programa consiste en acercarse a las niñas, niños y adolescentes para luego hacer un seguimiento a sus estudios, modo de vida, además de prevenir el consumo de drogas y alcohol, también el de prevenir toda forma de violencia y apoyarles en la elaboración de planes de vida. Los datos fueron relevados a partir de la recolección de información social
- Nota 2: Para la gestión 2025, el centro no reporta actividades debido al cierre temporal del programa, lo que ha interrumpido la prestación de estos servicios y el registro de nuevos datos.

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c94-principales-actividades-realizadas-por-ninas-ninos-y-adolescentes-traba/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=94&o=c`, API `GET cuadro/94`).
