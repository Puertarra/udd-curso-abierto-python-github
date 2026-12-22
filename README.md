# Curso abierto de Python y GitHub (UDD)

Curso gratuito de autoinstrucción para aprender las bases de **Python** y de **Git y GitHub** que pide un programa de formación en desarrollo de software. Son 13 notebooks, unas 24 horas, con ejercicios de dificultad creciente y pruebas automáticas que corres tú mismo. No hay profesores, notas ni plazos: avanzas a tu ritmo.

*Actividad de masificación del programa Desarrollador Fullstack de Agentes Conversacionales de Sistemas de IA de la Universidad del Desarrollo, financiado por CORFO.*

© 2026 Andrés Leiva-Araos. Contenido bajo licencia [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es); código bajo licencia MIT (ver `LICENSE` y `LICENSE-CODE`).

## Temario

| # | Notebook | Horas | Abrir en Colab |
|---|---|---|---|
| 01 | Entorno y primeros pasos | 2 | [Abrir](https://colab.research.google.com/github/Puertarra/udd-curso-abierto-python-github/blob/main/notebooks/01_entorno_y_primeros_pasos.ipynb) |
| 02 | GitHub I: tu repositorio | 1,5 | Necesita terminal: Codespaces o tu computador |
| 03 | GitHub II: fork, rama y pull request | 1,5 | Necesita terminal: Codespaces o tu computador |
| 04 | Strings y listas | 2 | [Abrir](https://colab.research.google.com/github/Puertarra/udd-curso-abierto-python-github/blob/main/notebooks/04_strings_y_listas.ipynb) |
| 05 | Diccionarios, tuplas y conjuntos | 2 | [Abrir](https://colab.research.google.com/github/Puertarra/udd-curso-abierto-python-github/blob/main/notebooks/05_diccionarios_tuplas_y_conjuntos.ipynb) |
| 06 | Booleanos, `if` y `while` | 2 | [Abrir](https://colab.research.google.com/github/Puertarra/udd-curso-abierto-python-github/blob/main/notebooks/06_booleanos_if_y_while.ipynb) |
| 07 | `for` e iteración idiomática | 2 | [Abrir](https://colab.research.google.com/github/Puertarra/udd-curso-abierto-python-github/blob/main/notebooks/07_for_e_iteracion_idiomatica.ipynb) |
| 08 | Funciones y alcance | 2 | [Abrir](https://colab.research.google.com/github/Puertarra/udd-curso-abierto-python-github/blob/main/notebooks/08_funciones_y_alcance.ipynb) |
| 09 | Lambda, generadores y módulos | 1,5 | [Abrir](https://colab.research.google.com/github/Puertarra/udd-curso-abierto-python-github/blob/main/notebooks/09_lambda_generadores_y_modulos.ipynb) |
| 10 | Archivos, excepciones y depuración | 2 | [Abrir](https://colab.research.google.com/github/Puertarra/udd-curso-abierto-python-github/blob/main/notebooks/10_archivos_excepciones_y_depuracion.ipynb) |
| 11 | Clases y objetos | 2 | [Abrir](https://colab.research.google.com/github/Puertarra/udd-curso-abierto-python-github/blob/main/notebooks/11_clases_y_objetos.ipynb) |
| 12 | Proyecto final 1: archivos CSV | 2,5 | [Abrir](https://colab.research.google.com/github/Puertarra/udd-curso-abierto-python-github/blob/main/notebooks/12_proyecto_csv.ipynb) |
| 13 | Proyecto final 2: máquina Enigma | 2,5 | [Abrir](https://colab.research.google.com/github/Puertarra/udd-curso-abierto-python-github/blob/main/notebooks/13_proyecto_enigma.ipynb) |

Los notebooks 02 y 03 van al comienzo a propósito: en el 03 haces tu propio **fork** del curso, y desde ahí trabajas todo en él. Así guardas tu avance en GitHub y recibes las correcciones y las soluciones del curso con un solo comando.

## Cómo empezar

Elige dónde trabajar. No necesitas pagar nada ni usar servicios de inteligencia artificial pagados.

| Dónde | Cómo | Ventajas |
|---|---|---|
| **GitHub Codespaces** (recomendado) | Crea una cuenta en GitHub. Haz el notebook 01 en Colab o aquí mismo, y después de crear tu fork en el notebook 03, abre tu fork con **Code → Codespaces → Create codespace on main** | Todo en el navegador, con terminal y Git listos. La cuenta gratuita de GitHub trae horas mensuales de Codespaces suficientes para el curso (revisa los límites vigentes en tu cuenta) |
| **Google Colab** | Usa los enlaces *Abrir* de la tabla | Sin instalar nada. No sirve para los notebooks 02 y 03, que necesitan terminal |
| **Tu computador** | Instala Python 3.10 o superior, Git y VS Code (o Jupyter). Clona tu fork, crea un entorno con `python -m venv .venv` e instala `pip install -r requirements.txt` | Trabajas sin conexión |

## Guía de estudio

**Ritmo sugerido: dos notebooks por semana**, el mismo de la publicación de las soluciones. Con unas 4 horas semanales terminas en siete semanas.

**Cómo está hecho cada notebook.** Cada momento empieza con una **runa** que dice qué tipo de actividad es:

| Runa | Qué es |
|---|---|
| ᚨ Quiz | Una pregunta para pensar antes de seguir; la respuesta está plegada. Responde primero y después ábrela |
| ᚠ P0 · Ejecutar | Ejecutas un código, compruebas tu predicción y haces un cambio mínimo |
| ᚢ P1 · Completar | Completas el código en sus puntos clave y explicas una decisión |
| ᚱ P2 · Modificar | Adaptas un código a una condición nueva, con pistas si las necesitas |
| ᛒ P3 · Construir | Construyes una solución desde una especificación, con la rutina de tres celdas: plan y prueba, código, verificación |
| ᛏ P4 · Extender | Un problema abierto y opcional, para ir más allá |
| ᛞ Bitácora de IA | Si usaste una IA, anota cuál, para qué y cómo verificaste lo que te dio |
| ᛗ Autoexplicación | Una pregunta de cierre que respondes con tus palabras |

**Cómo estudiar con él.**

1. Ejecuta siempre primero la celda de **preparación**: carga las pruebas automáticas.
2. Lee las explicaciones; si algo no te queda claro, abre los recuadros **🔎 Saber más...**.
3. En cada peldaño, escribe tu código, ejecútalo y después ejecuta su celda de **comprobación**. Si algo falla, el mensaje te dice qué y con qué datos. Muchas comprobaciones vuelven a ejecutar tu código con otros datos: escribir el resultado a mano no pasa.
4. P0 a P3 son el recorrido completo de cada notebook; si los apruebas, puedes pasar al siguiente. P4 es para quien quiera más.
5. Usar IA está permitido y es parte del oficio. Lo que se aprende es a verificar lo que te entrega: por eso la bitácora pide qué corregiste y cómo lo comprobaste.
6. Responde la autoexplicación aunque nadie la lea: explicar con tus palabras es la forma más rápida de saber si entendiste.

**Si te quedas pegado.** Lee el mensaje de la comprobación, revisa la tabla de errores frecuentes del notebook, abre las pistas y, si nada de eso basta, espera la solución de ese notebook (ver el calendario).

## Soluciones

Las soluciones se publican en la carpeta `soluciones/`, dos notebooks por semana:

| Semana del | Ciclo 1 | Ciclo 2 |
|---|---|---|
| Notebooks 01 y 02 | 11 de enero de 2027 | 8 de marzo de 2027 |
| Notebooks 03 y 04 | 18 de enero | 15 de marzo |
| Notebooks 05 y 06 | 25 de enero | 22 de marzo |
| Notebooks 07 y 08 | 1 de febrero | 29 de marzo |
| Notebooks 09 y 10 | 8 de febrero | 5 de abril |
| Notebooks 11 y 12 | 15 de febrero | 12 de abril |
| Notebook 13 | 22 de febrero | 19 de abril |

El curso se repite en un segundo ciclo, que parte el 8 de marzo con el mismo ritmo. Para traer las soluciones a tu fork:

```bash
git pull upstream main
```

Tus notebooks están en `notebooks/` y las soluciones llegan a `soluciones/`, así que no chocan.

## Si encuentras un error

Abre un **issue** en este repositorio (pestaña *Issues*), con el notebook, la celda y lo que pasó. Los pull requests de práctica del curso van **dentro de tu fork**, no aquí.

## Contenido del repositorio

| Carpeta o archivo | Qué contiene |
|---|---|
| `notebooks/` | Los 13 notebooks del curso |
| `checks/` | Las pruebas automáticas que corres desde cada notebook |
| `data/` | Los archivos de datos de los ejercicios |
| `soluciones/` | Las soluciones, según el calendario |
| `.devcontainer/` | La configuración del entorno de Codespaces |
| `.github/` | Las automatizaciones del curso (publicación de soluciones y estadísticas) |

## Autor

Andrés Leiva-Araos, Universidad del Desarrollo. El curso parte de su curso de Fundamentos de Python, al que se agregaron los notebooks de GitHub.
