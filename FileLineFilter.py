import os

def filtrar_lineas_por_inicial(archivo_entrada, letra, archivo_salida):
    """
    Lee archivo_entrada y escribe en archivo_salida solo las líneas que
    comienzan con la letra indicada (sin distinguir mayúsculas/minúsculas).
    """
    if not os.path.exists(archivo_entrada):
        print(f"Error: El archivo '{archivo_entrada}' no existe.")
        return False
    
    letra = letra.lower()
    contador = 0
    
    try:
        with open(archivo_entrada, 'r', encoding='utf-8') as entrada:
            with open(archivo_salida, 'w', encoding='utf-8') as salida:
                for linea in entrada:
                    # Ignorar líneas vacías o solo espacios
                    linea_limpia = linea.strip()
                    if linea_limpia and linea_limpia[0].lower() == letra:
                        salida.write(linea)  # Conservamos el formato original (incluye \n)
                        contador += 1
        
        print(f"\nOperación completada:")
        print(f"- Archivo de entrada: {archivo_entrada}")
        print(f"- Letra buscada: '{letra.upper()}'")
        print(f"- Archivo de salida: {archivo_salida}")
        print(f"- Líneas filtradas: {contador}")
        return True
    
    except Exception as e:
        print(f"Error al procesar archivos: {e}")
        return False


def main():
    print("=== FileLineFilter - Filtro de líneas por inicial ===\n")
    
    while True:
        print("Opciones:")
        print("1. Filtrar líneas")
        print("2. Salir")
        opcion = input("\nElige una opción: ").strip()
        
        if opcion == '2' or opcion.lower() in ['salir', 'exit']:
            print("¡Hasta luego!")
            break
        
        if opcion != '1':
            print("Opción inválida. Intenta de nuevo.\n")
            continue
        
        archivo_entrada = input("Ruta del archivo de entrada: ").strip()
        if not archivo_entrada:
            print("Debes ingresar un archivo de entrada.\n")
            continue
        
        letra = input("Letra inicial a filtrar (ej: A, b, etc.): ").strip()
        if len(letra) != 1 or not letra.isalpha():
            print("Debes ingresar exactamente UNA letra (A-Z o a-z).\n")
            continue
        
        # Nombre sugerido para salida: original + _filtrado_letra
        nombre_base, extension = os.path.splitext(archivo_entrada)
        archivo_salida = f"{nombre_base}_filtrado_{letra.upper()}{extension}"
        
        print(f"\nArchivo de salida sugerido: {archivo_salida}")
        cambiar = input("¿Quieres cambiar el nombre de salida? (s/n): ").strip().lower()
        if cambiar == 's':
            archivo_salida = input("Nuevo nombre de archivo de salida: ").strip()
            if not archivo_salida:
                print("Nombre inválido. Usando el sugerido.")
        
        print("\nProcesando...")
        exito = filtrar_lineas_por_inicial(archivo_entrada, letra, archivo_salida)
        
        if exito:
            print("\n¿Quieres abrir el archivo de salida ahora? (s/n)")
            abrir = input().strip().lower()
            if abrir in ['s', 'si', 'y', 'yes']:
                try:
                    if os.name == 'nt':  # Windows
                        os.startfile(archivo_salida)
                    else:  # macOS / Linux
                        import subprocess
                        subprocess.run(['open' if os.name == 'posix' else 'xdg-open', archivo_salida])
                    print("Archivo abierto.")
                except:
                    print("No se pudo abrir automáticamente. Ábrelo manualmente.")
        
        print("\n" + "="*50 + "\n")


if __name__ == "__main__":
    main()
