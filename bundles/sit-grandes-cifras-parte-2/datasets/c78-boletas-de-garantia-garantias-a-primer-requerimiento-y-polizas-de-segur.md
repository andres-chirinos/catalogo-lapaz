---
type: Dataset
title: BOLETAS DE GARANTÍA, GARANTÍAS A PRIMER REQUERIMIENTO Y PÓLIZAS DE SEGURO DE CAUCIÓN SEGÚN DESCRIPCIÓN
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: GARANTÍAS (BOLETAS DE GARANTÍA, GARANTÍAS A PRIMER
  REQUERIMIENTO Y PÓLIZAS DE SEGURO DE CAUCIÓN) SEGÚN DESCRIPCIÓN, 2010 - 2021 (p) ((En número)). Fuente:
  Secretaría Ejecutiva Municipal - Dirección de Licitaciones y Contrataciones.'
resource: /nodes/c78-boletas-de-garantia-garantias-a-primer-requerimiento-y-polizas-de-segur/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c78-boletas-de-garantia-garantias-a-primer-requerimiento-y-polizas-de-segur/datapackage.yaml
  title: Contrato Frictionless Data Package de BOLETAS DE GARANTÍA, GARANTÍAS A PRIMER REQUERIMIENTO Y
    PÓLIZAS DE SEGURO DE CAUCIÓN SEGÚN DESCRIPCIÓN
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=78&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=78
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c78-boletas-de-garantia-garantias-a-primer-requerimiento-y-polizas-de-segur/datapackage.yaml
    sha256: 60067c8ae30ddc4e999eba82df7f353479c3b10c2eb182ebe4efb0b1ea56dbda
  distributions:
  - path: /nodes/c78-boletas-de-garantia-garantias-a-primer-requerimiento-y-polizas-de-segur/data.csv
    sha256: 6f5c33e00cc461d73e1bed37c0055dc67ffe47b70c366b59cb081e90b6989f77
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# BOLETAS DE GARANTÍA, GARANTÍAS A PRIMER REQUERIMIENTO Y PÓLIZAS DE SEGURO DE CAUCIÓN SEGÚN DESCRIPCIÓN

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: GARANTÍAS (BOLETAS DE GARANTÍA, GARANTÍAS A PRIMER REQUERIMIENTO Y PÓLIZAS DE SEGURO DE CAUCIÓN) SEGÚN DESCRIPCIÓN, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `78` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Ejecutiva Municipal - Dirección de Licitaciones y Contrataciones
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-10-14T23:19:36.132Z`
- **Registros extraídos:** 96 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c78-boletas-de-garantia-garantias-a-primer-requerimiento-y-polizas-de-segur/datapackage.yaml) y [`data.csv`](../nodes/c78-boletas-de-garantia-garantias-a-primer-requerimiento-y-polizas-de-segur/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Toda la información consignada es completa responsabilidad de los funcionarios encargados de su registro

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c78-boletas-de-garantia-garantias-a-primer-requerimiento-y-polizas-de-segur/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=78&o=c`, API `GET cuadro/78`).
