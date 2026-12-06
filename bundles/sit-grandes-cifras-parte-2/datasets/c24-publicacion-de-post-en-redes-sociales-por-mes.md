---
type: Dataset
title: PUBLICACIÓN DE POST EN REDES SOCIALES POR MES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PUBLICACIÓN DE POST EN REDES SOCIALES POR AÑO, 2015
  - 2021 (p) ((En número)). Fuente: Despacho Alcalde Municipal - Dirección de Comunicación.'
resource: /nodes/c24-publicacion-de-post-en-redes-sociales-por-mes/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c24-publicacion-de-post-en-redes-sociales-por-mes/datapackage.yaml
  title: Contrato Frictionless Data Package de PUBLICACIÓN DE POST EN REDES SOCIALES POR MES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=24&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=24
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c24-publicacion-de-post-en-redes-sociales-por-mes/datapackage.yaml
    sha256: 1b6fe55df188090cc05f0e82e043812b496c4dc392d187f39967b3fea6f9be4c
  distributions:
  - path: /nodes/c24-publicacion-de-post-en-redes-sociales-por-mes/data.csv
    sha256: 7feff38b933583c47ecbabb0c2e3f2f4137d24f6c21a51839dffd8aaaa644c77
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2015-01-01'
      end: '2025-12-31'
---

# PUBLICACIÓN DE POST EN REDES SOCIALES POR MES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PUBLICACIÓN DE POST EN REDES SOCIALES POR AÑO, 2015 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `24` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Despacho Alcalde Municipal - Dirección de Comunicación
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-11T22:16:49.597Z`
- **Registros extraídos:** 132 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c24-publicacion-de-post-en-redes-sociales-por-mes/datapackage.yaml) y [`data.csv`](../nodes/c24-publicacion-de-post-en-redes-sociales-por-mes/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: En la gestión 2015 se creo la Unidad de Redes Sociales
- Nota 2: Las redes sociales se constituyen en una herramienta de difusión e interacción sin costo y directa con el ciudadano, por lo que fueron utilizadas en lugar de los medios de comunicación tradicionales. Asimismo hubo un importante incremento en el material en nuevas plataformas digitales como TikTok e Instagram, dándole más fuerza a las mismas
- n.c.: No corresponde
- s.d.: Sin dato

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c24-publicacion-de-post-en-redes-sociales-por-mes/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=24&o=c`, API `GET cuadro/24`).
