---
type: Dataset
title: PROGRAMA DE SENSIBILIZACIÓN TURÍSTICA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PROGRAMA DE SENSIBILIZACIÓN TURÍSTICA, 2010 - 2021
  (p) ((En número)). Fuente: Secretaria Ejecutiva Municipal - Dirección de Actividades Económicas, Promoción
  de Inversiones y Turismo.'
resource: /nodes/c47-programa-de-sensibilizacion-turistica/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c47-programa-de-sensibilizacion-turistica/datapackage.yaml
  title: Contrato Frictionless Data Package de PROGRAMA DE SENSIBILIZACIÓN TURÍSTICA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=47&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=47
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c47-programa-de-sensibilizacion-turistica/datapackage.yaml
    sha256: 4f55a6063abdf522b2d87d8205ab6a55edec9094036ba9d9afa8dfe812dfa490
  distributions:
  - path: /nodes/c47-programa-de-sensibilizacion-turistica/data.csv
    sha256: f00908eac8cc25b17320479f4e6ed97f91bb3c3b7d704f89a1050ebe841e4554
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PROGRAMA DE SENSIBILIZACIÓN TURÍSTICA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PROGRAMA DE SENSIBILIZACIÓN TURÍSTICA, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `47` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Ejecutiva Municipal - Dirección de Actividades Económicas, Promoción de Inversiones y Turismo
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-11T18:43:41.947Z`
- **Registros extraídos:** 64 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c47-programa-de-sensibilizacion-turistica/datapackage.yaml) y [`data.csv`](../nodes/c47-programa-de-sensibilizacion-turistica/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: A partir del 2009 son dos los facilitadores a cargo del programa y se incrementa el número de profesores y estudiantes capacitados
- Nota 2: A partir del cambio en la estructura organizacional del GAMLP la Dirección de Promoción Turística en Junio del año 2015 se denomina Agencia Municipal para el Desarrollo Turístico La Paz Maravillosa y depende de Despacho del Alcalde Municipal, en este sentido la ejecución del Programa de Sensibilización Turística avanza al 50% por motivos de presupuesto y para dar una reestructuración al mismo
- Nota 3: En la gestión 2016 el programa de sensibilización estuvo orientado a la zonas rurales, como forma de estimular un turismo consciente y responsable. Asimismo, se acompañó la actividad con sus respectivos recorridos
- Nota 4: El programa de capacitación Super Host tiene como objetivo de potenciar las capacidades humanas y técnicas a través de la formación Súper Host (Super Anfitrión) como medio de transmisión de experiencias extraordinarias, relacionadas al buen trato y hospitalidad en torno al turismo, para generar sentido de valor y pertenencia en cada ciudadano
- Nota 5: Durante la gestión 2026 se retoman las acciones de sensibilización turística, mediante la programación de diversas capacitaciones orientadas a fortalecer los conocimientos y capacidades de los actores vinculados al turismo y promover una cultura de hospitalidad y atención al visitante.

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c47-programa-de-sensibilizacion-turistica/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=47&o=c`, API `GET cuadro/47`).
