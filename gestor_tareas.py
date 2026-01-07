import json
import os

def cargar_tareas():
    """Carga las tareas desde un archivo JSON."""
    if os.path.exists('tareas.json'):
        try:
            with open('tareas.json', 'r') as archivo:
                return json.load(archivo)
        except json.JSONDecodeError:
            return []
    return []

def guardar_tareas(tareas):
    """Guarda las tareas en un archivo JSON."""
    with open('tareas.json', 'w') as archivo:
        json.dump(tareas, archivo, indent=2)

def mostrar_tareas(tareas, completadas=False):
    """Muestra las tareas pendientes o completadas."""
    estado = 'Completadas' if completadas else 'Pendientes'
    print(f"\n=== Tareas {estado} ===")
    tareas_consultadas = [t for t in tareas if  t['completada']==completadas]
    if not tareas_consultadas:
        print(f"No hay tareas {estado}.")
        return
    
    for i, tarea in enumerate(tareas_consultadas, 1):
        print(f"{i}. {tarea['titulo']} - {tarea['descripcion']}")


def agregar_tarea(tareas):
    """Agrega una nueva tarea."""
    titulo = input("Ingrese el título de la nueva tarea: ")
    descripcion = input("Ingrese la descripción de la tarea: ")
    
    nueva_tarea = {
        'titulo': titulo,
        'descripcion': descripcion,
        'completada': False
    }
    
    tareas.append(nueva_tarea)
    guardar_tareas(tareas)
    print("Tarea agregada con éxito.")

def marcar_completada(tareas):
    """Marca una tarea como completada."""
    # Obtener lista de tareas pendientes
    tareas_pendientes = [t for t in tareas if not t['completada']]
    
    if not tareas_pendientes:
        print("\nNo hay tareas pendientes para marcar como completadas.")
        return
    
    # Mostrar tareas pendientes
    mostrar_tareas(tareas, completadas=False)
    
    try:
        seleccion = int(input("\nSeleccione el número de tarea a marcar como completada: "))
        if 1 <= seleccion <= len(tareas_pendientes):
            # Encontrar y marcar la tarea como completada
            tarea_seleccionada = tareas_pendientes[seleccion - 1]
            tarea_seleccionada['completada'] = True
            # Guardar cambios
            guardar_tareas(tareas)
            print("Tarea marcada como completada.")
        else:
            print("Número de tarea inválido.")
    except ValueError:
        print("Por favor, ingrese un número válido.")

def mostrar_menu():
    """Muestra el menú principal."""
    print("\n=== Gestor de Tareas ===")
    print("1. Mostrar tareas pendientes")
    print("2. Mostrar tareas completadas")
    print("3. Agregar nueva tarea")
    print("4. Marcar tarea como completada")
    print("5. Salir")

def main():
    """Función principal del programa."""
    tareas = cargar_tareas()
    
    while True:
        mostrar_menu()
        # mostrar opciones
        opcion = input("\nSeleccione una opción: ")

        if opcion == "1":
            mostrar_tareas(tareas, completadas=False)
        elif opcion == "2":
            mostrar_tareas(tareas, completadas=True)
        elif opcion == "3":
            agregar_tarea(tareas)
        elif opcion == "4":
            marcar_completada(tareas)
        elif opcion == "5":
            print("\n¡Hasta luego! Gracias por usar el Gestor de Tareas.")
            break
        else:
            print("\nOpción inválida. Por favor, seleccione una opción válida.")

if __name__ == "__main__":
    main()
