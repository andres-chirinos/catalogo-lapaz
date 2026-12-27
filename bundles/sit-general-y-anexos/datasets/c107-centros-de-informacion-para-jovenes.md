---
type: Dataset
title: CENTROS DE INFORMACIÓN PARA JÓVENES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CENTROS DE INFORMACIÓN PARA JÓVENES, 2021 (p) (Centros
  de información). Fuente: Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral
  –Instituto de la Juventud.'
resource: /nodes/c107-centros-de-informacion-para-jovenes/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-4
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c107-centros-de-informacion-para-jovenes/datapackage.yaml
  title: Contrato Frictionless Data Package de CENTROS DE INFORMACIÓN PARA JÓVENES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=107&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=107
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c107-centros-de-informacion-para-jovenes/datapackage.yaml
    sha256: ef0a888af021a53379993718826d797fd85463d14a1e7f8452002fbf7b62fcd9
  distributions:
  - path: /nodes/c107-centros-de-informacion-para-jovenes/data.csv
    sha256: a65dc44397de4e4fd9c22ee479af7a8e5de18e84d95b1ca9930e9f3c0d5de50d
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2021-01-01'
      end: '2021-12-31'
---

# CENTROS DE INFORMACIÓN PARA JÓVENES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CENTROS DE INFORMACIÓN PARA JÓVENES, 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `107` (Capítulo 4: Anexos)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral –Instituto de la Juventud
- **Unidad de medida:** Centros de información
- **Última actualización SIT:** `2026-09-30T15:41:42.138Z`
- **Registros extraídos:** 17 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c107-centros-de-informacion-para-jovenes/datapackage.yaml) y [`data.csv`](../nodes/c107-centros-de-informacion-para-jovenes/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Las Casas de la Juventud fueron implementadas el año 2007 y comenzaron a funcionar en la gestión 2008. En la gestión 2005 se cambio la denominación y actualmente Centros de información y formación para jóvenes (Ley Municipal autonómica Nº 253 Por las juventudes del municipio de La Paz, septiembre 2017)
- (1) La gestión 2021 los CIJ reinicio las actividades con la modalidad semipresencial, sin dejar de lado la modalidad virtual, siendo este medio de mayor interacción y acceso para los jóvenes, CIJ Max Paredes cesó el servicio debido a que la Sub alcaldía Max Paredes requería el espacio
- (2) En la gestión 2024 y 2025 las actividades del Macro distrito de Cotahuma, también se realizaron en la Sede Social de Pasankeri ubicado detrás del Mercado Km 7

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c107-centros-de-informacion-para-jovenes/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=107&o=c`, API `GET cuadro/107`).
