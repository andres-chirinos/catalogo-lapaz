---
type: Dataset
title: CASOS REGISTRADOS EN LOS SERVICIOS LEGALES INTEGRALES, POR TIPO DE CASO SEGÚN MACRODISTRITO DE
  PROCEDENCIA DE LA VÍCTIMA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CASOS REGISTRADOS EN LOS SERVICIOS LEGALES INTEGRALES,
  POR TIPO DE CASO SEGÚN MACRODISTRITO DE PROCEDENCIA DE LA VÍCTIMA, 2010 - 2021 (p) ((En número)). Fuente:
  Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral -Unidad de Defensoría
  Municipal.'
resource: /nodes/c129-casos-registrados-en-los-servicios-legales-integrales-por-tipo-de-caso/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c129-casos-registrados-en-los-servicios-legales-integrales-por-tipo-de-caso/datapackage.yaml
  title: Contrato Frictionless Data Package de CASOS REGISTRADOS EN LOS SERVICIOS LEGALES INTEGRALES,
    POR TIPO DE CASO SEGÚN MACRODISTRITO DE PROCEDENCIA DE LA VÍCTIMA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=129&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=129
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c129-casos-registrados-en-los-servicios-legales-integrales-por-tipo-de-caso/datapackage.yaml
    sha256: bde40a5eab2af353788a33417f25dee2f1b2841d1ec1dd8d9b1e61de766c14b2
  distributions:
  - path: /nodes/c129-casos-registrados-en-los-servicios-legales-integrales-por-tipo-de-caso/data.csv
    sha256: 951a9234709db0e190f95cc16491c243b535897036e78df70bb4e91982a5e96d
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2021-12-31'
---

# CASOS REGISTRADOS EN LOS SERVICIOS LEGALES INTEGRALES, POR TIPO DE CASO SEGÚN MACRODISTRITO DE PROCEDENCIA DE LA VÍCTIMA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CASOS REGISTRADOS EN LOS SERVICIOS LEGALES INTEGRALES, POR TIPO DE CASO SEGÚN MACRODISTRITO DE PROCEDENCIA DE LA VÍCTIMA, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `129` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral -Unidad de Defensoría Municipal
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-11-13T14:52:21.783Z`
- **Registros extraídos:** 155 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c129-casos-registrados-en-los-servicios-legales-integrales-por-tipo-de-caso/datapackage.yaml) y [`data.csv`](../nodes/c129-casos-registrados-en-los-servicios-legales-integrales-por-tipo-de-caso/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Las tipologías de las gestiones 2013 y 2015 se ajustan a la Ley Nº 348 - Ley Integral para Garantizar a las Mujeres una Vida Libre de Violencia
- Nota 2: La Línea 156, realiza las acciones inmediatas, posteriormente los casos son derivados a las Plataformas Macrodistritales que correspondan

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c129-casos-registrados-en-los-servicios-legales-integrales-por-tipo-de-caso/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=129&o=c`, API `GET cuadro/129`).
