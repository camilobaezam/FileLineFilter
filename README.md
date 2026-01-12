# FileLineFilter

Un filtro de líneas simple en Python.  
Lee un archivo de texto y crea uno nuevo solo con las líneas que comienzan con una letra específica (sin distinguir mayúsculas/minúsculas).

Ideal para practicar:
- Lectura y escritura de archivos
- Uso de `strip()`, `lower()`
- Bucles `for` sobre líneas
- Manejo básico de errores
- Condicionales y filtrado de texto

## Características

- Filtra líneas que empiecen con una letra dada
- Conserva el formato original de las líneas (incluyendo espacios y saltos de línea)
- Nombre de archivo de salida sugerido automáticamente
- Opción de cambiar el nombre de salida
- Intenta abrir el archivo resultante automáticamente (Windows/macOS/Linux)
- Maneja errores básicos (archivo no existe, letra inválida, etc.)

## Requisitos

- Python 3.6 o superior
- No requiere librerías externas

## Instalación

1. Clona o descarga el repositorio:
   ```bash
   git clone https://github.com/camilobaezam/FileLineFilter.git
2. Entra al directorio: cd FileLineFilter

## Uso

Ejecuta el programa: python FileLineFilter.py

Ejemplo de interacción:

=== FileLineFilter - Filtro de líneas por inicial ===

Opciones:
1. Filtrar líneas
2. Salir

Elige una opción: 1

Ruta del archivo de entrada: cuentos.txt

Letra inicial a filtrar (ej: A, b, etc.): m

Archivo de salida sugerido: cuentos_filtrado_M.txt

¿Quieres cambiar el nombre de salida? (s/n): n

Procesando...

Operación completada:
- Archivo de entrada: cuentos.txt
- Letra buscada: 'M'
- Archivo de salida: cuentos_filtrado_M.txt
- Líneas filtradas: 12

¿Quieres abrir el archivo de salida ahora? (s/n): s

Archivo abierto.

## Ejemplo de archivo de entrada (cuentos.txt)

Manzana roja y jugosa 

Perro corre en el parque 

Mañana voy al cine 

Sol brillante en el cielo 

Luna llena esta noche 

Montaña alta y nevada 

Mar azul y profundo 

Músico toca guitarra 

Pájaro canta al amanecer 

Mundo lleno de colores 

Después de filtrar con letra "M" → el archivo de salida contendrá:

Manzana roja y jugosa 

Mañana voy al cine 

Montaña alta y nevada 

Mar azul y profundo 

Músico toca guitarra 

Mundo lleno de colores 

## Notas importantes

- La comparación no distingue mayúsculas/minúsculas (m = M)
- Líneas vacías o que solo tienen espacios no se consideran
- El programa conserva el salto de línea original de cada línea filtrada
- Si el archivo de salida ya existe, se sobrescribe

## Ideas para extender el proyecto

- Filtrar por palabra completa (no solo inicial)
- Opción para ignorar líneas vacías explícitamente
- Filtrar por varias letras a la vez
- Contar cuántas líneas se filtraron por cada letra
- Interfaz gráfica con tkinter o PyQt
- Soporte para expresiones regulares

## Autor

Camilo Baeza
