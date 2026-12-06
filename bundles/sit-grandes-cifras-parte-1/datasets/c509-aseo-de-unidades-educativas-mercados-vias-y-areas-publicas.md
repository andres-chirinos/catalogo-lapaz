---
type: Dataset
title: ASEO DE UNIDADES EDUCATIVAS, MERCADOS, VÍAS Y ÁREAS PÚBLICAS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ASEO DE UNIDADES EDUCATIVAS, MERCADOS, VÍAS Y ÁREAS
  PÚBLICAS, 2010 - 2021 (p) ((En número)). Fuente: Sistema de Regulación y Supervisión Municipal.'
resource: /nodes/c509-aseo-de-unidades-educativas-mercados-vias-y-areas-publicas/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c509-aseo-de-unidades-educativas-mercados-vias-y-areas-publicas/datapackage.yaml
  title: Contrato Frictionless Data Package de ASEO DE UNIDADES EDUCATIVAS, MERCADOS, VÍAS Y ÁREAS PÚBLICAS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=509&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=509
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c509-aseo-de-unidades-educativas-mercados-vias-y-areas-publicas/datapackage.yaml
    sha256: 039e2a951827d3715fdea95a6385fe5ff143491a53960c71b51c73110b59d5fe
  distributions:
  - path: /nodes/c509-aseo-de-unidades-educativas-mercados-vias-y-areas-publicas/data.csv
    sha256: b420f0dcf82527541ec4020d35795b53e3d3a6bc57fa01ffc6c602d4f36fe8da
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# ASEO DE UNIDADES EDUCATIVAS, MERCADOS, VÍAS Y ÁREAS PÚBLICAS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ASEO DE UNIDADES EDUCATIVAS, MERCADOS, VÍAS Y ÁREAS PÚBLICAS, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `509` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Sistema de Regulación y Supervisión Municipal
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-10-14T21:46:54.980Z`
- **Registros extraídos:** 80 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c509-aseo-de-unidades-educativas-mercados-vias-y-areas-publicas/datapackage.yaml) y [`data.csv`](../nodes/c509-aseo-de-unidades-educativas-mercados-vias-y-areas-publicas/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: El servicio de lavado realizado por la empresa TERSA S.A. no se adiciona en las estadísticas desde la gestión 2016, en virtud a que el registro se realiza por día trabajado y no así por la cantidad de lavados ejecutados
- (1) Los Paneles Informativos se implementaron a partir de la gestión 2013
- (2) En la gestión 2015 los lavados realizados corresponden a las dos empresas concesionarias SABENPE S.A. y TERSA S.A.
- (3) En la gestión 2016 se encargaron del servicio las empresa TERSA y SABENPE hasta el 24 de noviembre y a partir del 25 de noviembre la Asociación Accidental "La Paz Limpia" reemplazó a SABENPE
- (4) En la gestión 2017 se realizó el cambio de metodología de recolección utilizando contenedores de RRSS
- (5) La limpieza de los paneles informativos no es parte del nuevo contrato con la empresa de aseo "La Paz Limpia"
- (6) El servicio de aseo fue combinado con la desinfección de mercados, plazas, parques, vías y áreas públicas
- SABENPE: Empresa de Saneamiento y Servicios Ambientales
- TERSA: Tratamiento Especializado de Residuos Sólidos y Servicios Ambientales S.A.: Sociedad Anónima
- RRSS: Residuos Sólidos

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c509-aseo-de-unidades-educativas-mercados-vias-y-areas-publicas/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=509&o=c`, API `GET cuadro/509`).
