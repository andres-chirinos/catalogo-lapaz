---
type: Dataset
title: RESULTADOS PLATAFORMA DE ACELERACIÓN DE EMPRESAS - ARTESANOS CAPACITADOS (1) Y EXPOSITORES DE LA
  EXPO JOYERÍA Y ARTESANÍA SEGÚN RUBRO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RESULTADOS PLATAFORMA DE ACELERACIÓN DE EMPRESAS
  - ARTESANOS CAPACITADOS (1) Y EXPOSITORES DE LA EXPO JOYERÍA Y ARTESANÍA SEGÚN RUBRO, 2010 - 2021 (p)
  ((En número de personas, Número de asistencias y bolivianos)). Fuente: Secretaría Municipal de Desarrollo
  Económico - Dirección de Competitividad e Inversiones.'
resource: /nodes/c400-resultados-plataforma-de-aceleracion-de-empresas-artesanos-capacitados/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c400-resultados-plataforma-de-aceleracion-de-empresas-artesanos-capacitados/datapackage.yaml
  title: Contrato Frictionless Data Package de RESULTADOS PLATAFORMA DE ACELERACIÓN DE EMPRESAS - ARTESANOS
    CAPACITADOS (1) Y EXPOSITORES DE LA EXPO JOYERÍA Y ARTESANÍA SEGÚN RUBRO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=400&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=400
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c400-resultados-plataforma-de-aceleracion-de-empresas-artesanos-capacitados/datapackage.yaml
    sha256: 66157e94b28fabb10f3a2a4c7e74e0216bc88f684fedc4049304ac348ade3793
  distributions:
  - path: /nodes/c400-resultados-plataforma-de-aceleracion-de-empresas-artesanos-capacitados/data.csv
    sha256: ab6f92a30d74e7f82071c209d6fdbf3eb380f66bf46847a656197d738e0fac9c
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# RESULTADOS PLATAFORMA DE ACELERACIÓN DE EMPRESAS - ARTESANOS CAPACITADOS (1) Y EXPOSITORES DE LA EXPO JOYERÍA Y ARTESANÍA SEGÚN RUBRO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RESULTADOS PLATAFORMA DE ACELERACIÓN DE EMPRESAS - ARTESANOS CAPACITADOS (1) Y EXPOSITORES DE LA EXPO JOYERÍA Y ARTESANÍA SEGÚN RUBRO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `400` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Económico - Dirección de Competitividad e Inversiones
- **Unidad de medida:** (En número de personas, Número de asistencias y bolivianos)
- **Última actualización SIT:** `2026-09-10T19:33:34.438Z`
- **Registros extraídos:** 288 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c400-resultados-plataforma-de-aceleracion-de-empresas-artesanos-capacitados/datapackage.yaml) y [`data.csv`](../nodes/c400-resultados-plataforma-de-aceleracion-de-empresas-artesanos-capacitados/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: En el programa de la Expo Joyería & Artesanía los artesanos pueden beneficiarse hasta un máximo de tres versiones contando con el subsidio del 100%. A partir del cuarto año los artesanos que deseen participar en el programa, deberán postular para participar en la feria, presentando una propuesta de nuevos productos, diseños y decoración de stand; la propuesta tiene que ser lo suficientemente buena para que destaque y se encuentre entre los seleccionados. Una vez seleccionado podrá comprar un stand
- Nota 2: En 2017 se modificó la estructura de la "Expo Joyería y Artesanía", dando la posibilidad de participar del "Show Room de la Expo Joyería y Artesanía" a los 20 artesanos con puntuación más alta en las capacitaciones y posterior presentación de productos
- Nota 3: En las gestiones 2020 y 2021 debido a la Pandemia por Covid-19 no se pudo realizar la "Expo Joyería y Artesanía". Posterior a la pandemia, no se volvieron a disponer recursos económicos para la organización y puesta en marcha que por información recabada anteriormente, se contaba con un presupuesto para la misma, asimismo cabe aclarar que esta actividad no se refleja en los indicadores de la actual gestión
- (1) Los artesanos capacitados, son aquellos que de manera previa a la Expo Joyería Artesanía fueron objeto de un proceso de asistencia técnica y capacitación de acuerdo a su rubro. Los expositores, son el total de artesanos que expusieron sus productos en la Expo Joyería Artesanía y los más destacados del sector artesanal
- (2) A partir de la gestión 2012 se ha contemplado la participación de la Escuela Taller La Paz, puesto que la escuela capacitando a jóvenes en los rubros de madera y hierro forjado
- (3) No existe número de artesanos aprobados de capacitación debido a que estos se capacitan directamente en sus programas como nuevos emprendimientos y se les da un stand por programa para promocionarlos
- (4) En 2018 la Feria se realizó en coordinación con el Gobierno Autónomo Departamental de La Paz, 25 artesanos participaron por parte del GAMLP en la misma, sin embargo todo el evento fue financiado por ambas instituciones por lo que beneficio en conjunto a 78 artesanos
- CITE: Centro de Innovación Tecnológica
- CPEM: Centro de Promoción Económica Pedro Domingo Murillo
- (5) Desde el año 2020 la 2025 se dejo de realizar la actividad ya que no se contaba con presupuesto para la ejecucion.

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c400-resultados-plataforma-de-aceleracion-de-empresas-artesanos-capacitados/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=400&o=c`, API `GET cuadro/400`).
