# Trabajo Final Reconocmiento de Patrones

* Autor: Alfredo Rodríguez
* Primer Semestre
* Maestría en Ciencia de la Ingeniería


## Prerequisitos

1. Python 3.12
2. UV Astral [Instalar](https://docs.astral.sh/uv/getting-started/installation/)

## Instalación

Una vez instalado el uv deberemos de hacer los siguientes pasos:

Crear el venv y activarlo:

```
uv venv 
source .venv/bin/activate
```

Instalar todas las dependencias:

```
uv add -r requirements.txt
```

Una vez instaladas las dependencias, podemos ejecutar el programa:

```
uv run main.py  --help

Usage: main.py [OPTIONS] COMMAND [ARGS]...

Options:
  --help  Show this message and exit.

Commands:
  decision-tree
  kmeans
  perceptron
  regressions

```

## Árbol de Decisión

```
uv run main.py decision-tree
***
...
***
Decision tree saved as 'diabetes_decision_tree.png'
```

Nota: Para ejecutar exportar el arbol a png es necesario instalar los binarios de GraphViz's para eso nos podemos ayudar de la siguiente [liga](https://stackoverflow.com/questions/28312534/graphvizs-executables-are-not-found-python-3-4)

Finalmente el arbol esta exportado a diabetes_decision_tree.png

![alt text](diabetes_decision_tree.png "Title")

## K-medias

```
uv run main.py kmeans
```

Aquí mostrara una gráfica al finalizar la ejecución.

## Perceptron

```
uv run main.py perceptron
```

Aquí mostrara una gráfica al finalizar la ejecución.

## Regresión

```
uv run main.py regressions
```
Aquí mostrara una gráfica al finalizar la ejecución.

