---
type: Dataset
title: PLATAFORMA DE EMPLEABILIDAD - ATENCIONES DEL "CENTRO DE JÓVENES Y EMPLEO DE LA PAZ" POR ÁREA DE
  SERVICIO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PLATAFORMA DE EMPLEABILIDAD - ATENCIONES DEL "CENTRO
  DE JÓVENES Y EMPLEO DE LA PAZ" POR ÁREA DE SERVICIO, 2011 - 2021 (p) ((En número)). Fuente: Secretaría
  Ejecutiva Municipal - Dirección de Actividades Económicas, Promoción de Inversiones y Turismo.'
resource: /nodes/c401-plataforma-de-empleabilidad-atenciones-del-centro-de-jovenes-y-empleo/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c401-plataforma-de-empleabilidad-atenciones-del-centro-de-jovenes-y-empleo/datapackage.yaml
  title: Contrato Frictionless Data Package de PLATAFORMA DE EMPLEABILIDAD - ATENCIONES DEL "CENTRO DE
    JÓVENES Y EMPLEO DE LA PAZ" POR ÁREA DE SERVICIO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=401&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=401
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c401-plataforma-de-empleabilidad-atenciones-del-centro-de-jovenes-y-empleo/datapackage.yaml
    sha256: eb2de1f4fdb81501c65c6dbcba69fcedad19ca17ae199bf972c00ade1b0d6274
  distributions:
  - path: /nodes/c401-plataforma-de-empleabilidad-atenciones-del-centro-de-jovenes-y-empleo/data.csv
    sha256: 6d65c2b48bfe581776494c9c2b7ffdc06056b60afe37c39ad564793c3a9f8e47
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2011-01-01'
      end: '2021-12-31'
---

# PLATAFORMA DE EMPLEABILIDAD - ATENCIONES DEL "CENTRO DE JÓVENES Y EMPLEO DE LA PAZ" POR ÁREA DE SERVICIO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PLATAFORMA DE EMPLEABILIDAD - ATENCIONES DEL "CENTRO DE JÓVENES Y EMPLEO DE LA PAZ" POR ÁREA DE SERVICIO, 2011 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `401` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Ejecutiva Municipal - Dirección de Actividades Económicas, Promoción de Inversiones y Turismo
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-07T19:49:27.242Z`
- **Registros extraídos:** 105 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c401-plataforma-de-empleabilidad-atenciones-del-centro-de-jovenes-y-empleo/datapackage.yaml) y [`data.csv`](../nodes/c401-plataforma-de-empleabilidad-atenciones-del-centro-de-jovenes-y-empleo/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Desde 2019 se contabilizo el curso de liderazgo dentro del curso de emprendimiento y el curso de genero dentro del curso de orientación vocacional
- (1) Los atendidos son aquellos jóvenes registrados en el CJE y que han recibido al menos un servicio
- (2) Las asesorías son sesiones personalizadas prestadas por los encargados de cada servicio
- (3) Los talleres internos son promovidos y ejecutados para usuarios del CJE sin la intervención de otras instituciones
- (4) Los talleres externos son promovidos y ejecutados en coordinación con colegios u otras instituciones
- (5) Se realiza seguimiento a las/los jóvenes que asisten al centro después de un mes en empleo, tres meses en Orientación Vocacional y tres meses en Emprendimiento
- CJE: Centro de Jóvenes y Empleo

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c401-plataforma-de-empleabilidad-atenciones-del-centro-de-jovenes-y-empleo/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=401&o=c`, API `GET cuadro/401`).
