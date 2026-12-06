---
type: Dataset
title: INSTRUMENTOS NORMATIVOS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INSTRUMENTOS NORMATIVOS, 2010 - 2021 (p) ((En número)).
  Fuente: Despacho Alcalde Municipal - Dirección General de Asuntos Jurídicos.'
resource: /nodes/c14-instrumentos-normativos/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c14-instrumentos-normativos/datapackage.yaml
  title: Contrato Frictionless Data Package de INSTRUMENTOS NORMATIVOS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=14&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=14
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c14-instrumentos-normativos/datapackage.yaml
    sha256: 3c55edcaba9024b378e162582570e7b8c5cc066b90ea49cb9391cb8dda76a216
  distributions:
  - path: /nodes/c14-instrumentos-normativos/data.csv
    sha256: c83808d3bee49550732541a52589e299faa9874921c837f2bbaae497694f194a
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INSTRUMENTOS NORMATIVOS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INSTRUMENTOS NORMATIVOS, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `14` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Despacho Alcalde Municipal - Dirección General de Asuntos Jurídicos
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-24T20:32:25.386Z`
- **Registros extraídos:** 64 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c14-instrumentos-normativos/datapackage.yaml) y [`data.csv`](../nodes/c14-instrumentos-normativos/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Incluye resoluciones para adjudicaciones
- (2) Incluye resoluciones administrativas de unidades sin Asesor Legal
- (3) Incluye Actas de Entendimiento, Comodatos, Usufructos, etc
- (4) Incluye la inscripción de Propiedad Municipal en Derechos Reales

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c14-instrumentos-normativos/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=14&o=c`, API `GET cuadro/14`).
