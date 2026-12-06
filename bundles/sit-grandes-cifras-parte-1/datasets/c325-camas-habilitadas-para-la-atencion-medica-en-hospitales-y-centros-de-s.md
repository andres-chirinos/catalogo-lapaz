---
type: Dataset
title: CAMAS HABILITADAS PARA LA ATENCIÓN MÉDICA EN HOSPITALES Y CENTROS DE SALUD POR MACRODISTRITO Y
  DISTRITO
description: 'MUNICIPIO DE LA PAZ: CAMAS HABILITADAS PARA LA ATENCIÓN MÉDICA EN HOSPITALES Y CENTROS DE
  SALUD DEL MUNICIPIO POR MACRODISTRITO Y DISTRITO, 2010 - 2021 (p) ((En número)). Fuente: Ministerio
  de Salud y Deportes - Sistema Nacional de Información en Salud.'
resource: /nodes/c325-camas-habilitadas-para-la-atencion-medica-en-hospitales-y-centros-de-s/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c325-camas-habilitadas-para-la-atencion-medica-en-hospitales-y-centros-de-s/datapackage.yaml
  title: Contrato Frictionless Data Package de CAMAS HABILITADAS PARA LA ATENCIÓN MÉDICA EN HOSPITALES
    Y CENTROS DE SALUD POR MACRODISTRITO Y DISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=325&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=325
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c325-camas-habilitadas-para-la-atencion-medica-en-hospitales-y-centros-de-s/datapackage.yaml
    sha256: 1464ec9de8e4ba3c8005ec2be516ef9f4d2ea5057e0252eb73466bda8b8164f4
  distributions:
  - path: /nodes/c325-camas-habilitadas-para-la-atencion-medica-en-hospitales-y-centros-de-s/data.csv
    sha256: 03b36368d272c8f3f99c96fa9606424507ad0df82620e738056885f90d551ff9
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2024-12-31'
---

# CAMAS HABILITADAS PARA LA ATENCIÓN MÉDICA EN HOSPITALES Y CENTROS DE SALUD POR MACRODISTRITO Y DISTRITO

MUNICIPIO DE LA PAZ: CAMAS HABILITADAS PARA LA ATENCIÓN MÉDICA EN HOSPITALES Y CENTROS DE SALUD DEL MUNICIPIO POR MACRODISTRITO Y DISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `325` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Ministerio de Salud y Deportes - Sistema Nacional de Información en Salud
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2025-07-09T20:02:51.835Z`
- **Registros extraídos:** 345 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c325-camas-habilitadas-para-la-atencion-medica-en-hospitales-y-centros-de-s/datapackage.yaml) y [`data.csv`](../nodes/c325-camas-habilitadas-para-la-atencion-medica-en-hospitales-y-centros-de-s/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Los centros de salud no corresponden únicamente a los centros administrados por el Gobierno Municipal
- (1) A partir de la gestión 2013 se han tomado en cuenta las camas habilitadas tanto de instituciones públicas, de convenio como de privadas
- (2) La información de la disponibilidad de camas en las redes de salud mostradas por distrito, se encuentra actualizada a diciembre de 2013, no encontrándose disponible mayor información en el SNIS-VE para la gestión 2014

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c325-camas-habilitadas-para-la-atencion-medica-en-hospitales-y-centros-de-s/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=325&o=c`, API `GET cuadro/325`).
