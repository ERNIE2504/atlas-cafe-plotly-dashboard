
# Atlas del Café | Dashboard con Plotly y Dash

## Integrantes

- **José Ernesto Solís Ramírez** — A01706233
- **Omar López Roble** — A01706180

## Descripción del proyecto

Este proyecto tiene como objetivo realizar un análisis exploratorio de datos sobre la calidad del café arábica mediante visualizaciones interactivas utilizando Plotly y Dash.

Se desarrollaron 10 gráficos que permiten identificar patrones, tendencias, distribuciones y relaciones entre los diferentes atributos sensoriales del café, considerando aspectos como su país de origen, método de procesamiento, aroma, sabor, acidez y puntuación de calidad.

Además, se implementó un dashboard interactivo que permite seleccionar cada visualización y consultar su interpretación correspondiente.

## Dataset

**Nombre:** Coffee Quality Data (CQI May-2023)

**Fuente:** Kaggle

**Enlace:** https://www.kaggle.com/datasets/fatihb/coffee-quality-data-cqi

El conjunto de datos contiene 207 observaciones y 41 variables originales provenientes de evaluaciones reales de calidad del café realizadas por el Coffee Quality Institute.

Se seleccionó este dataset porque permite explorar información real sobre la producción y calidad del café desde diferentes perspectivas. Su combinación de variables numéricas y categóricas facilita la creación de visualizaciones diversas y relevantes.

## Tecnologías utilizadas

- Python
- Pandas
- NumPy
- Plotly
- Dash
- Google Colab
- Git y GitHub

## Visualizaciones

El proyecto incluye las siguientes 10 visualizaciones:

| No. | Gráfico | Descripción |
|---|---|---|
| 1 | Histograma con rug | Distribución de la calidad del café |
| 2 | Barras horizontales | Países con más muestras evaluadas |
| 3 | Boxplot | Calidad del café por país |
| 4 | Violin plot | Calidad según el método de procesamiento |
| 5 | Scatter plot | Relación entre aroma y sabor |
| 6 | Heatmap | Correlación entre atributos sensoriales |
| 7 | Gráfico de puntos | Promedio de atributos sensoriales |
| 8 | Radar | Perfil sensorial por método de procesamiento |
| 9 | Treemap | Composición de las muestras por origen y procesamiento |
| 10 | Scatter plot 3D | Relación entre acidez, cuerpo y balance |

Cada visualización incluye una descripción e interpretación de los resultados, además de elementos interactivos como tooltips, anotaciones y rugs, cuando corresponde.

## Esquemas de color

Para mantener una identidad visual coherente, se utilizaron tres esquemas cromáticos inspirados en los tonos naturales del café.

### Paleta monocromática

- `#4B2E20`
- `#795038`
- `#A47148`
- `#C89B6D`
- `#E9D5BA`

Se utiliza principalmente para representar distribuciones, frecuencias y magnitudes, manteniendo una coherencia visual entre los elementos.

### Paleta complementaria

- `#A47148`
- `#487BA4`

Se utiliza para destacar contrastes y facilitar la identificación de relaciones entre variables.

### Paleta triádica aproximada

- `#A47148`
- `#7148A4`
- `#48A471`

Se utiliza para diferenciar categorías y grupos de datos sin generar una jerarquía visual innecesaria.

## Funcionalidades del dashboard

- Menú desplegable para seleccionar una de las 10 visualizaciones.
- Actualización dinámica de la gráfica seleccionada.
- Actualización automática del título.
- Descripción e interpretación correspondiente a cada gráfica.
- Interactividad mediante tooltips, zoom y selección de elementos, según el tipo de gráfico.
- Identificación de ambos integrantes del equipo.

## Estructura del repositorio

```text
atlas-cafe-plotly-dashboard/
│
├── data/
│   ├── df_arabica_clean.csv
│   └── LEEME.txt
│
├── analisis.ipynb
├── dashboard.py
├── graficas.py
├── requirements.txt
└── README.md
```

### Descripción de los archivos

- `analisis.ipynb`: Notebook con el análisis exploratorio, las 10 visualizaciones y sus interpretaciones.
- `dashboard.py`: Aplicación interactiva desarrollada con Dash.
- `graficas.py`: Funciones para el procesamiento de datos y la generación de gráficos.
- `requirements.txt`: Dependencias necesarias para ejecutar el proyecto.
- `data/`: Carpeta destinada al conjunto de datos.
- `README.md`: Documentación general del proyecto.

## Instalación y ejecución

### 1. Clonar el repositorio

```bash
git clone URL_DEL_REPOSITORIO
cd atlas-cafe-plotly-dashboard
```

### 2. Descargar el dataset

Descargar el conjunto de datos directamente desde Kaggle:

https://www.kaggle.com/datasets/fatihb/coffee-quality-data-cqi

Colocar el archivo `df_arabica_clean.csv` dentro de la carpeta `data/`.

Revisar la licencia del dataset antes de redistribuirlo.

### 3. Instalar las dependencias

```bash
python -m pip install -r requirements.txt
```

### 4. Ejecutar el dashboard

```bash
python dashboard.py
```

### 5. Acceder al dashboard

Abrir la siguiente dirección en el navegador:

http://127.0.0.1:8050/

## Ejecución del notebook

1. Ingresar a Google Colab.
2. Abrir el archivo `analisis.ipynb`.
3. Cargar el dataset descargado desde Kaggle.
4. Ejecutar todas las celdas del notebook.
5. Consultar las visualizaciones y sus interpretaciones.

## Distribución del trabajo

### Ernesto

- Selección y descarga del dataset.
- Limpieza y análisis exploratorio de datos.
- Revisión de las visualizaciones 1 a 5.
- Justificación de los esquemas de color.
- Organización del repositorio.

### Omar

- Revisión de las visualizaciones 6 a 10.
- Implementación del dashboard interactivo.
- Configuración del menú desplegable y callbacks.
- Validación de la actualización dinámica de las gráficas.
- Documentación y pruebas de funcionamiento.

