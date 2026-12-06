---
type: Dataset
title: ATENCIÓN LEGAL, TALLERES DE DIFUSIÓN Y PROMOCIÓN SOBRE LA TENENCIA DE LA MASCOTA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ATENCIÓN LEGAL Y DE DIFUSIÓN DE LA MASCOTA, 2015-2022
  (p) ((En número)). Fuente: Desarrollo Humano -Dirección de Atención Social Integral -Unidad de Atención
  Integral de Animales y Zoonosis.'
resource: /nodes/c612-atencion-legal-talleres-de-difusion-y-promocion-sobre-la-tenencia-de-l/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c612-atencion-legal-talleres-de-difusion-y-promocion-sobre-la-tenencia-de-l/datapackage.yaml
  title: Contrato Frictionless Data Package de ATENCIÓN LEGAL, TALLERES DE DIFUSIÓN Y PROMOCIÓN SOBRE
    LA TENENCIA DE LA MASCOTA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=612&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=612
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c612-atencion-legal-talleres-de-difusion-y-promocion-sobre-la-tenencia-de-l/datapackage.yaml
    sha256: 3e41c4a3060c546206bb1a5ee6bb17a558ced467aef906bc8de80fb33632f21b
  distributions:
  - path: /nodes/c612-atencion-legal-talleres-de-difusion-y-promocion-sobre-la-tenencia-de-l/data.csv
    sha256: f9540c2edbc54e42744d5851353feefaa2f55bd939653b0dac3030771bd30360
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2015-01-01'
      end: '2025-12-31'
---

# ATENCIÓN LEGAL, TALLERES DE DIFUSIÓN Y PROMOCIÓN SOBRE LA TENENCIA DE LA MASCOTA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ATENCIÓN LEGAL Y DE DIFUSIÓN DE LA MASCOTA, 2015-2022 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `612` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Desarrollo Humano -Dirección de Atención Social Integral -Unidad de Atención Integral de Animales y Zoonosis
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-24T22:34:50.470Z`
- **Registros extraídos:** 55 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c612-atencion-legal-talleres-de-difusion-y-promocion-sobre-la-tenencia-de-l/datapackage.yaml) y [`data.csv`](../nodes/c612-atencion-legal-talleres-de-difusion-y-promocion-sobre-la-tenencia-de-l/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) La atención de denuncias legales, desapoderamientos, demoliciones y desalojos se atienden en cumplimiento a solicitudes legales emitidas por los Juzgados de materia Civil y Comercial de la ciudad de La Paz, por requerimiento Fiscal emitido por el Ministerio Publico y Salas Consitucionales, en cumplimiento al codigo procedimiento civil. y requirimientos de Sub alcaldías, Gobierno Autónomo Departamental de La Paz, y DIRCABI del Ministerio de Gobierno
- (2) En atención al articulo 59 de la Ley Municipal 239 La Unidad de Salud Integral de Animales y Zoonosis promueve la difusión y socialización destinada a incentivar el Bienestar Animal, promoviendo adopción, esterilización y tenencia responsable de animales de compañía

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c612-atencion-legal-talleres-de-difusion-y-promocion-sobre-la-tenencia-de-l/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=612&o=c`, API `GET cuadro/612`).
