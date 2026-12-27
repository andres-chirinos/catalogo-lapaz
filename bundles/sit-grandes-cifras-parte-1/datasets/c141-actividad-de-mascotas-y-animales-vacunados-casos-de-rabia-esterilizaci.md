---
type: Dataset
title: ACTIVIDAD DE MASCOTAS Y ANIMALES VACUNADOS, CASOS DE RABIA, ESTERILIZACIÓN (1)
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ACTIVIDADES DE LA UNIDAD DE SALUD INTEGRAL DE ANIMALES
  Y ZOONOSIS (1), 2010 - 2021 (p) ((En número)). Fuente: Secretaria Municipal de Desarrollo Humano -Dirección
  de Atención Social Integral -Unidad de Atención Integral de Animales y Zoonosis.'
resource: /nodes/c141-actividad-de-mascotas-y-animales-vacunados-casos-de-rabia-esterilizaci/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c141-actividad-de-mascotas-y-animales-vacunados-casos-de-rabia-esterilizaci/datapackage.yaml
  title: Contrato Frictionless Data Package de ACTIVIDAD DE MASCOTAS Y ANIMALES VACUNADOS, CASOS DE RABIA,
    ESTERILIZACIÓN (1)
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=141&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=141
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c141-actividad-de-mascotas-y-animales-vacunados-casos-de-rabia-esterilizaci/datapackage.yaml
    sha256: 24e799e61a061dd92ab3415108e0810ac1448e6045b989a91c58187cd99d7c5a
  distributions:
  - path: /nodes/c141-actividad-de-mascotas-y-animales-vacunados-casos-de-rabia-esterilizaci/data.csv
    sha256: 6f663b791407de0fbce16065b0fa3bb6ddb500b4df452a3aae3230b85db44507
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# ACTIVIDAD DE MASCOTAS Y ANIMALES VACUNADOS, CASOS DE RABIA, ESTERILIZACIÓN (1)

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ACTIVIDADES DE LA UNIDAD DE SALUD INTEGRAL DE ANIMALES Y ZOONOSIS (1), 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `141` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral -Unidad de Atención Integral de Animales y Zoonosis
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-10T15:46:18.422Z`
- **Registros extraídos:** 160 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c141-actividad-de-mascotas-y-animales-vacunados-casos-de-rabia-esterilizaci/datapackage.yaml) y [`data.csv`](../nodes/c141-actividad-de-mascotas-y-animales-vacunados-casos-de-rabia-esterilizaci/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: El segundo Caso Positivo atendido es de la ciudad de El Alto (incubación), dando positivo (sintomatología y diagnóstico positivo) en la ciudad de La Paz (Zona Central)
- (1) Incluye vacunación de animales contra la rabia, seguimiento de animales sospechosos de rabia, control de la cisticercosis, campañas de fumigación en colegios, mercados y campañas de control de ratones, esterilizaciones de mascotas
- (2) La desratización tiene por objeto la eliminación de ratones de un determinado ambiente. Puede ser concebida desde dos aspectos: (1) Pasiva que se orienta a la modificación de las condiciones ambientales y trata de limitar la expansión de dichas especies. (2) Activa cuyo objetivo es el control de población de ratones a través del uso de biológico. Esto se aplica a las unidades educativas, mercados, establecimientos de salud, instituciones públicas y privadas
- (3) Operaciones quirúrgicas realizadas a mascotas con el fin de prevenir la reproducción de animales
- (4) Unidades Educativas, mercados, ambientes municipales y plazas
- (5) A partir de la gestión 2015, de acuerdo a Ley 700 de 1ro de junio del año 2015, no se realizan las capturas de animales callejeros

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c141-actividad-de-mascotas-y-animales-vacunados-casos-de-rabia-esterilizaci/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=141&o=c`, API `GET cuadro/141`).
