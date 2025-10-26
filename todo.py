import subprocess
import sys
import os

def menu():
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print("=" * 50)
        print("  ANALIZADOR LÉXICO - MENÚ PRINCIPAL")
        print("=" * 50)
        print("\n1. 🔨 Compilar analizador léxico")
        print("2. 🚀 Ejecutar GUI")
        print("3. 🧪 Ejecutar pruebas")
        print("4. 🗑️  Limpiar archivos generados")
        print("5. 📦 Compilar + Ejecutar")
        print("6. ❌ Salir")
        print("\n" + "=" * 50)
        
        opcion = input("\nSelecciona una opción (1-6): ").strip()
        
        if opcion == '1':
            subprocess.run([sys.executable, 'compilar.py'])
        elif opcion == '2':
            subprocess.run([sys.executable, 'bin/gui_analizador.py'])
        elif opcion == '3':
            print("\n🧪 Ejecutando pruebas...")
            # Aquí puedes agregar tus pruebas
            input("\nPresiona Enter para continuar...")
        elif opcion == '4':
            subprocess.run([sys.executable, 'limpiar.py'])
        elif opcion == '5':
            print("\n🔨 Compilando...")
            result = subprocess.run([sys.executable, 'compilar.py'])
            if result.returncode == 0:
                print("\n🚀 Ejecutando GUI...")
                subprocess.run([sys.executable, 'bin/gui_analizador.py'])
        elif opcion == '6':
            print("\n👋 ¡Hasta luego!")
            sys.exit(0)
        else:
            print("\n❌ Opción inválida")
            input("\nPresiona Enter para continuar...")

if __name__ == '__main__':
    try:
        menu()
    except KeyboardInterrupt:
        print("\n\n👋 ¡Hasta luego!")
        sys.exit(0)