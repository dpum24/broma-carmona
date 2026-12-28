"""
Broma de "hackeo falso" para terminal/consola.
- Ventana de consola NORMAL: se puede minimizar, mover y cerrar con la X,
  Alt+F4 o el Administrador de tareas en cualquier momento.
- No modifica archivos, no accede a datos reales, no se conecta a nada,
  no requiere permisos de administrador, no se instala ni persiste.
- Al final muestra el mensaje de "es broma".

Para convertirlo en .exe con PyInstaller (desde la terminal, en esta carpeta):
    pip install -r requirements.txt
    pyinstaller --onefile --console --name "Actualizacion_Windows" broma_terminal.py

El .exe resultante aparecerá en la carpeta "dist".
"""

import sys
import time
import random

# Colorama hace que los códigos de color funcionen también en cmd.exe de Windows.
try:
    from colorama import init, Fore, Style
    init()
except ImportError:
    class _Dummy:
        def __getattr__(self, name):
            return ""
    Fore = Style = _Dummy()


def escribir(texto, velocidad=0.02, color=Fore.GREEN):
    """Efecto de texto escribiéndose letra a letra."""
    for letra in texto:
        sys.stdout.write(color + letra + Style.RESET_ALL)
        sys.stdout.flush()
        time.sleep(velocidad)
    print()


def barra_progreso(etiqueta, duracion=2.5, ancho=30):
    """Barra de progreso falsa."""
    pasos = 40
    for i in range(pasos + 1):
        pct = int(i / pasos * 100)
        llenado = int(ancho * i / pasos)
        barra = "█" * llenado + "░" * (ancho - llenado)
        sys.stdout.write(f"\r{Fore.RED}{etiqueta} [{barra}] {pct}%{Style.RESET_ALL}")
        sys.stdout.flush()
        time.sleep(duracion / pasos)
    print()


def main():
    try:
        escribir("Iniciando comprobación del sistema...", 0.015, Fore.CYAN)
        time.sleep(0.5)

        escribir("[ALERTA] Se ha detectado acceso no autorizado.", 0.015, Fore.RED)
        time.sleep(0.6)

        barra_progreso("Extrayendo credenciales guardadas")
        barra_progreso("Accediendo a datos bancarios")
        barra_progreso("Enviando información a servidor remoto")

        print()
        escribir("Conexión establecida con 192.168.X.XXX...", 0.015, Fore.RED)
        time.sleep(0.8)

        lineas_random = [
            "Descifrando contraseñas almacenadas...",
            "Localizando archivos personales...",
            "Comprobando historial de navegación...",
            "Buscando tarjetas guardadas...",
        ]
        random.shuffle(lineas_random)
        for linea in lineas_random:
            escribir(linea, 0.012, Fore.YELLOW)
            time.sleep(0.3)

        print()
        time.sleep(1)

        print(Fore.GREEN + "=" * 50 + Style.RESET_ALL)
        escribir("Tranquilo, es broma 😄", 0.04, Fore.GREEN)
        escribir("No se ha tocado ni robado nada de tu equipo.", 0.02, Fore.GREEN)
        print(Fore.GREEN + "=" * 50 + Style.RESET_ALL)

        print()
        input(Fore.CYAN + "Pulsa ENTER para cerrar..." + Style.RESET_ALL)

    except KeyboardInterrupt:
        print()
        print(Fore.GREEN + "Cerrado." + Style.RESET_ALL)


if __name__ == "__main__":
    main()
