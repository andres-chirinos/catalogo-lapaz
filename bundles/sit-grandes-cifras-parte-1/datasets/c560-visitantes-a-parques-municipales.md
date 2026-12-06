---
type: Dataset
title: VISITANTES A PARQUES MUNICIPALES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: VISITANTES A PARQUES MUNICIPALES, 2010 - 2022 (p)
  ((En número de personas)). Fuente: Empresa Municipal de Áreas Verdes, Parques y Forestación.'
resource: /nodes/c560-visitantes-a-parques-municipales/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c560-visitantes-a-parques-municipales/datapackage.yaml
  title: Contrato Frictionless Data Package de VISITANTES A PARQUES MUNICIPALES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=560&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=560
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c560-visitantes-a-parques-municipales/datapackage.yaml
    sha256: f1ec57ab5e6f056643f21b49447f5a16aeb47faefe4052dca3d654ddc1bc17e0
  distributions:
  - path: /nodes/c560-visitantes-a-parques-municipales/data.csv
    sha256: fa97ad70d4eaf70326f4b5d0efce8aa44c7608f71cb4961fa63606f209f5cf99
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# VISITANTES A PARQUES MUNICIPALES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: VISITANTES A PARQUES MUNICIPALES, 2010 - 2022 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `560` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Empresa Municipal de Áreas Verdes, Parques y Forestación
- **Unidad de medida:** (En número de personas)
- **Última actualización SIT:** `2026-09-21T20:51:16.764Z`
- **Registros extraídos:** 192 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c560-visitantes-a-parques-municipales/datapackage.yaml) y [`data.csv`](../nodes/c560-visitantes-a-parques-municipales/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) En el mes de julio de la gestión 2015, se incrementó el número de espacios administrados por EMAVERDE, llegando a un total de 11. Los visitantes corresponden a los parques: La Florida, Tupac Katari, Valle del Sol, Bartolina Sisa, Jardín Botánico, Parque Urbano Central, Pura Pura y Las Cebras
- (2) En la gestión 2017 se promulga la resolución ejecutiva 451/2017 que permite el ingreso gratuito de niños menores de 12 años a todos los parques administrados todos los miércoles del año y los feriados nacionales: La Florida, Tupac Katari, Valle del Sol, Bartolina Sisa, Jardín Botánico, Parque Urbano Central, Pura Pura y Las Cebras
- (3) De las ultimas 4 gestiones la 2019 ha sido la más baja en afluencia de personas Mayores y Menores
- (4) En la gestión 2020 producto de la cuarentena se restringe el acceso del público a los espacios generando una drástica caída en el número de visitantes
- (5) Debido a que en el Parque Bartolina Sisa y Las Cebras, no se cobra el ingreso entonces se tiene una estimación que se obtiene del porcentaje promedio de la asistencia a mingitorios de todos los parques en relacion a los ingresos, porcentaje que se aplica a los parques mencionados
- (6) Debido a que en los parques Bartolina Sisa y Las Cebras no se cobra el ingreso, se tomó como referencia para el dato reportado, el uso de mingitorios
- (7) En la gestión 2024, una riada provocó daños significativos en las instalaciones del Parque Bartolina Sisa, lo que obligó al cierre del mismo desde marzo. Asimismo, la ruptura de tuberías de EPSAS en inmediaciones del Parque La Florida generó una inundación interna. Ambos eventos afectaron la operatividad de los espacios y ocasionaron una disminución en la afluencia de visitantes
- (8) A partir del 25 de septiembre de 2025 y mediante Resolución 787/2025, EMAVERDE inició con la apertura del Parque Bartolina Sisa, toda vez que el mismo fue rehabilitado en su infraestructura por el GAMLP

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c560-visitantes-a-parques-municipales/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=560&o=c`, API `GET cuadro/560`).
