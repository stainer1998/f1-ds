# f1-ds

Proyecto de ciencia de datos con Python aplicada a la Fórmula 1. Es el portafolio de un plan de estudio de 26 semanas (más una fase opcional de deep learning) en el que se usan datos reales de F1 para aprender Python, pandas, SQL, Excel y Power BI.

Un mismo dato se resuelve con varias herramientas (por ejemplo SQL y pandas) para comparar resultados y entender cuándo conviene cada una.

## Fases

| Fase | Tema | Estado |
|---|---|---|
| 0 | Entorno y repaso de Python | En curso |
| 1 | pandas, SQL y Excel con datos históricos | Pendiente |
| 2 | Visualización y Power BI | Pendiente |
| 3 | Estadística | Pendiente |
| 4 | Machine learning | Pendiente |
| 5 | Proyecto integrador | Pendiente |
| 6 | Deep learning (opcional) | Pendiente |

## Fuentes de datos

- [FastF1](https://docs.fastf1.dev): resultados, calendario, tiempos por vuelta y telemetría.
- [Jolpica-F1](https://api.jolpi.ca/ergast/f1/): resultados históricos desde 1950 (reemplaza a Ergast).
- [OpenF1](https://openf1.org): telemetría, clima e intervalos desde 2023.

## Estructura

```
├── notebooks/   notebooks, uno por fase
├── sql/         consultas SQL (DuckDB)
├── src/         funciones reutilizables
├── data/        datos descargados (no se versiona)
├── cache/       caché de FastF1 (no se versiona)
└── f1.duckdb    base de datos local (no se versiona)
```

Los datos, la caché y la base de datos están en el `.gitignore`: en el repositorio solo van el código, los notebooks y la documentación.

## Puesta en marcha

Requiere Python 3.12 o superior y [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/stainer1998/f1-ds.git
cd f1-ds
uv sync
```

Dependencias principales: `fastf1`, `duckdb`, `pandas`, `pyarrow`, `requests` y `matplotlib`.
