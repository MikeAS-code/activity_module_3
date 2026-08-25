# Web Scraping Practice — Un Mate

Práctica de **Web Scraping con Python** orientada a la extracción de información estructurada desde una página de producto.

El objetivo es desarrollar un scraper capaz de obtener información directamente desde el **HTML** del sitio utilizando XPath y transformar los resultados en una estructura de datos que posteriormente pueda ser exportada con Pandas.

---

## 1. Objetivo

Construir un scraper en Python que visite una página de producto del sitio:

```text
https://www.un-mate.com.ar/
```

y extraiga la información requerida directamente desde su HTML.

El scraper deberá utilizar:

* Python 3.12
* `curl_cffi`
* `lxml`
* `pandas`

No se deberán utilizar Selenium, Playwright, BeautifulSoup ni APIs externas para obtener los datos solicitados.

---

## 2. Campos requeridos

Por cada producto se deberán extraer los siguientes campos:

```text
url
title
price
image_main
images
description
similar_products
```

### `title`

Nombre o título principal del producto.

Ejemplo:

```python
{
    "title": "Mate Térmico de Acero Inoxidable Re Black"
}
```

---

### `price`

Precio actual del producto.

El valor deberá ser normalizado a un tipo numérico cuando sea posible.

Ejemplo:

```python
{
    "price": 56000.00
}
```

Evitar devolver:

```python
"$56.000,00"
```

como valor final si puede convertirse correctamente a:

```python
56000.00
```

---

### `image_main`

URL de la imagen principal del producto.

Ejemplo:

```python
{
    "image_main": "https://example.com/product-image.webp"
}
```

La URL deberá ser absoluta.

Si el HTML devuelve una URL relativa o protocol-relative como:

```text
//example.com/image.webp
```

deberá normalizarse a:

```text
https://example.com/image.webp
```

---

### `images`

Lista con todas las imágenes disponibles del producto.

Ejemplo:

```python
{
    "images": [
        "https://example.com/image-1.webp",
        "https://example.com/image-2.webp",
        "https://example.com/image-3.webp"
    ]
}
```

Requisitos:

* Debe ser una lista.
* No debe contener imágenes duplicadas.
* Las URLs deben ser absolutas.
* No deben agregarse valores vacíos.

---

### `description`

Descripción completa del producto.

Ejemplo:

```python
{
    "description": "Mate térmico de acero inoxidable..."
}
```

Se deberá intentar conservar correctamente el contenido textual de la descripción.

El resultado final no deberá contener etiquetas HTML como:

```html
<p>
<br>
<strong>
<ul>
<li>
```

La descripción deberá ser texto limpio.

---

## 3. Productos similares

El campo:

```text
similar_products
```

deberá ser una lista de objetos.

Cada producto similar deberá contener:

```text
title
url
price
image
```

La estructura esperada será:

```python
{
    "similar_products": [
        {
            "title": "Producto similar 1",
            "url": "https://www.un-mate.com.ar/producto-1",
            "price": 68000.00,
            "image": "https://example.com/product-1.webp"
        },
        {
            "title": "Producto similar 2",
            "url": "https://www.un-mate.com.ar/producto-2",
            "price": 85000.00,
            "image": "https://example.com/product-2.webp"
        }
    ]
}
```

### Requisitos

Cada elemento deberá contener obligatoriamente:

```text
title
url
price
image
```

Las URLs de producto e imagen deberán ser absolutas.

Los precios deberán normalizarse a valores numéricos cuando sea posible.

---

## 4. Estructura final esperada

El resultado de un producto deberá tener una estructura similar a:

```python
{
    "url":"URL del producto",
    "title": "Nombre del producto",
    "price": 56000.00,
    "image_main": "https://example.com/main-image.webp",
    "images": [
        "https://example.com/image-1.webp",
        "https://example.com/image-2.webp"
    ],
    "description": "Descripción del producto.",
    "similar_products": [
        {
            "title": "Producto relacionado",
            "url": "https://www.un-mate.com.ar/producto-relacionado",
            "price": 68000.00,
            "image": "https://example.com/product.webp"
        }
    ]
}
```

---

# 5. Tecnologías obligatorias

## Python

El proyecto deberá desarrollarse utilizando:

```text
Python 3.12
```

Verificar la versión instalada con:

```bash
python --version
```

o:

```bash
python3 --version
```

El resultado esperado debe ser similar a:

```text
Python 3.12.x
```

---

## curl_cffi

Las solicitudes HTTP deberán realizarse utilizando:

```python
from curl_cffi import requests
```

No utilizar:

```python
import requests
```

del paquete tradicional `requests`.

Ejemplo de importación:

```python
from curl_cffi import requests
```

---

## lxml

El procesamiento del HTML deberá realizarse utilizando:

```python
from lxml import html
```

Ejemplo:

```python
tree = html.fromstring(response.text)
```

Los elementos deberán localizarse principalmente utilizando:

```text
XPath
```

Ejemplo conceptual:

```python
tree.xpath("...")
```

Los XPath específicos necesarios para resolver el ejercicio deberán ser investigados por el desarrollador.

---

## pandas

Pandas deberá utilizarse para estructurar y/o exportar los resultados.

Importación:

```python
import pandas as pd
```

Al finalizar el scraping, los resultados deberán poder convertirse a un:

```python
pd.DataFrame
```

---

# 6. Estructura del proyecto

El proyecto deberá contener como mínimo:

```text
web-scraping-practice/
│
├── main.py
├── config.py
├── requirements.txt
├── README.md
│
└── output/
```

El directorio:

```text
output/
```

podrá utilizarse para almacenar los resultados generados por el scraper.

Por ejemplo:

```text
output/products.csv
```

---

# 7. Archivo `requirements.txt`

El proyecto deberá incluir:

```text
curl_cffi
lxml
pandas
```

Contenido mínimo:

```txt
curl_cffi
lxml
pandas
```

Posteriormente las dependencias podrán fijarse a versiones específicas si fuera necesario.

---

# 8. Archivo `config.py`

El archivo:

```text
config.py
```

deberá contener las configuraciones generales utilizadas por el scraper.

Por ejemplo:

```python
URL_BASE = "https://www.un-mate.com.ar"
```

También podrá contener elementos como:

```text
HEADERS
TIMEOUT
URL_BASE
OUTPUT_PATH
```

La configuración deberá mantenerse separada de la lógica principal del scraper.

No colocar toda la configuración directamente dentro de `main.py`.

---

# 9. Archivo `main.py`

El archivo:

```text
main.py
```

será el punto de entrada principal del programa.

Deberá encargarse de:

1. Realizar la solicitud HTTP.
2. Validar la respuesta.
3. Convertir el HTML utilizando `lxml`.
4. Extraer los campos mediante XPath.
5. Normalizar los datos.
6. Construir la estructura del producto.
7. Procesar los productos similares.
8. Crear un DataFrame con Pandas.
9. Exportar los resultados.

Se recomienda separar la lógica en funciones o clases para evitar tener todo el código dentro de un único bloque.

---

# 10. Creación del entorno virtual

Antes de instalar las dependencias se deberá crear un entorno virtual.

## Windows

Desde la carpeta del proyecto:

```bash
py -3.12 -m venv venv
```

Activarlo:

```bash
venv\Scripts\activate
```

Si se utiliza Git Bash:

```bash
source venv/Scripts/activate
```

---

## Linux / macOS

Crear el entorno:

```bash
python3.12 -m venv venv
```

Activarlo:

```bash
source venv/bin/activate
```

---

## Verificar el entorno

Una vez activado:

```bash
python --version
```

Deberá mostrar:

```text
Python 3.12.x
```

---

# 11. Instalación de dependencias

Con el entorno virtual activado:

```bash
pip install -r requirements.txt
```

También se puede actualizar previamente `pip`:

```bash
python -m pip install --upgrade pip
```

y luego ejecutar:

```bash
pip install -r requirements.txt
```

---

# 12. Ejecución

El scraper deberá poder ejecutarse mediante:

```bash
python main.py
```

No debería ser necesario modificar manualmente código interno cada vez que se ejecuta.

---

# 13. Solicitudes HTTP

Las solicitudes deberán realizarse utilizando `curl_cffi`.

Se deberá validar como mínimo:

* Status code.
* Contenido de la respuesta.
* Posibles errores de conexión.

Ejemplo conceptual:

```python
from curl_cffi import requests

response = requests.get(
    url,
    headers=...,
    timeout=...
)

if response.status_code == 200:
    ...
```

El desarrollador deberá implementar un manejo adecuado de errores.

---

# 14. Extracción desde HTML

Los campos requeridos deberán obtenerse desde el HTML recibido por la solicitud HTTP.

El documento deberá convertirse utilizando:

```python
tree = html.fromstring(response.text)
```

Posteriormente se deberán utilizar expresiones XPath.

Ejemplo:

```python
values = tree.xpath("...")
```

No asumir que un XPath siempre devolverá resultados.

Evitar patrones inseguros como:

```python
value = tree.xpath("...")[0]
```

sin verificar primero que exista el elemento.

Una opción más segura sería:

```python
values = tree.xpath("...")

value = values[0] if values else None
```

---

# 15. Normalización

Los datos extraídos del HTML normalmente necesitan ser normalizados antes de almacenarse.

El scraper deberá contemplar al menos los siguientes casos.

## Textos

Eliminar espacios innecesarios:

```text
"    Mate Re Black   "
```

deberá convertirse en:

```text
"Mate Re Black"
```

---

## Precios

Un precio como:

```text
$150.000,00
```

deberá poder convertirse a:

```python
150000.00
```

Se deberá contemplar el formato utilizado en Argentina:

```text
.
```

como separador de miles y:

```text
,
```

como separador decimal.

---

## URLs

Una URL:

```text
/products/example
```

deberá transformarse en una URL absoluta.

Por ejemplo:

```text
https://www.un-mate.com.ar/products/example
```

De igual manera:

```text
//example.com/image.webp
```

deberá convertirse en:

```text
https://example.com/image.webp
```

---

## Listas

Los campos como:

```text
images
similar_products
```

deberán ser siempre listas.

Si no existen resultados:

```python
[]
```

es preferible a:

```python
None
```

cuando conceptualmente el campo representa una colección.

---

# 16. Exportación con Pandas

Los productos obtenidos deberán almacenarse en una lista.

Ejemplo conceptual:

```python
records = []

records.append(product)
```

Luego deberán poder transformarse en un DataFrame:

```python
df = pd.DataFrame(records)
```

Finalmente se deberá generar como mínimo un archivo:

```text
output/products.csv
```

utilizando:

```python
df.to_csv(...)
```

El archivo deberá generarse sin incluir el índice interno de Pandas.

---

# 17. Manejo de errores

El scraper no deberá detenerse abruptamente ante errores simples de extracción.

Se deberán contemplar situaciones como:

```text
Página no disponible
Status code diferente de 200
Elemento HTML inexistente
Precio vacío
Imagen inexistente
Lista de productos similares vacía
Timeout
Error de conexión
HTML inesperado
```

Utilizar `try / except` solamente donde tenga sentido.

No utilizar un único:

```python
except:
```

para ocultar todos los errores sin identificar qué ocurrió.

---

# 18. Requisitos funcionales

El scraper deberá cumplir con los siguientes requisitos:

* Utilizar Python 3.12.
* Utilizar `curl_cffi` para las solicitudes HTTP.
* Utilizar `lxml` para procesar el HTML.
* Utilizar XPath para localizar los elementos.
* Utilizar Pandas para estructurar/exportar los resultados.
* Extraer la información desde el HTML.
* Normalizar precios.
* Normalizar URLs.
* Evitar imágenes duplicadas.
* Manejar campos inexistentes.
* Extraer productos similares.
* Generar un archivo CSV.
* Mantener configuración y lógica separadas.
* Poder ejecutarse desde `main.py`.

---

# 19. Campos obligatorios

Cada producto deberá tener:

```text
title
price
image_main
images
description
similar_products
```

Cada elemento dentro de:

```text
similar_products
```

deberá contener:

```text
title
url
price
image
```

---

# 20. Criterios de evaluación

La práctica podrá evaluarse teniendo en cuenta:

### Extracción

Los datos obtenidos corresponden correctamente al producto.

### XPath

Los selectores utilizados son suficientemente robustos y no dependen innecesariamente de posiciones absolutas.

Evitar XPath frágiles como:

```text
/html/body/div[2]/div[4]/div[1]/div[2]/h1
```

cuando exista una forma más estable de localizar el elemento.

### Normalización

Precios, URLs, imágenes y textos están correctamente normalizados.

### Estructura

El proyecto mantiene una separación clara entre:

```text
configuración
requests
parsing
normalización
exportación
```

### Manejo de errores

La ausencia de un campo individual no provoca que falle todo el scraper.

### Código

Se valorará:

* Legibilidad.
* Nombres descriptivos.
* Reutilización de funciones.
* Baja duplicación de código.
* Manejo de valores `None`.
* Separación de responsabilidades.

---

# 21. Restricciones

Para esta práctica no utilizar:

```text
BeautifulSoup
Selenium
Playwright
Scrapy
```

El objetivo es practicar específicamente:

```text
HTTP requests
HTML parsing
XPath
normalización
estructuración de datos
```

utilizando:

```text
curl_cffi
lxml
pandas
```

---

# 22. Resultado esperado

Al finalizar la práctica se deberá poder ejecutar:

```bash
python main.py
```

y generar un archivo:

```text
output/products.csv
```

con la información extraída.

Además, internamente cada producto deberá mantener una estructura equivalente a:

```python
{
    "url":str|None,
    "title": str | None,
    "price": float | None,
    "image_main": str | None,
    "images": list[str],
    "description": str | None,
    "similar_products": [
        {
            "title": str | None,
            "url": str | None,
            "price": float | None,
            "image": str | None
        }
    ]
}
```

---

# 23. Objetivo de aprendizaje

Al completar esta práctica el desarrollador debería ser capaz de:

* Realizar solicitudes HTTP con `curl_cffi`.
* Comprender la estructura de un documento HTML.
* Navegar HTML utilizando XPath.
* Diferenciar datos simples de estructuras anidadas.
* Normalizar precios argentinos.
* Normalizar URLs.
* Extraer múltiples imágenes.
* Procesar listas de productos relacionados.
* Diseñar funciones reutilizables para scraping.
* Manejar datos faltantes sin detener el scraper.
* Transformar registros con Pandas.
* Exportar resultados a CSV.
* Organizar un pequeño proyecto de Web Scraping de manera profesional.
