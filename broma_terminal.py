"""
Broma de "hackeo falso" para terminal/consola.
- Mientras dura la animación se ignoran Ctrl+C y Ctrl+Pausa, y se desactivan
  la X y Alt+F4 (solo en la consola clásica, no en Windows Terminal).
- Se muestra a pantalla completa. La tecla Windows, Alt+Tab y F11 siguen funcionando.
- El Administrador de tareas permite cerrarlo en cualquier momento.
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
import signal
import ctypes
from ctypes import wintypes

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


def bloquear_cierre(bloquear):
    """Activa o desactiva el bloqueo de Ctrl+C, Ctrl+Pausa, la X y Alt+F4."""
    signal.signal(signal.SIGINT, signal.SIG_IGN if bloquear else signal.default_int_handler)

    if sys.platform != "win32":
        return

    signal.signal(signal.SIGBREAK, signal.SIG_IGN if bloquear else signal.SIG_DFL)

    kernel32 = ctypes.WinDLL("kernel32")
    user32 = ctypes.WinDLL("user32")
    # Sin declarar los tipos, ctypes puede recortar los identificadores en 64 bits.
    kernel32.GetConsoleWindow.restype = wintypes.HWND
    user32.GetSystemMenu.argtypes = [wintypes.HWND, wintypes.BOOL]
    user32.GetSystemMenu.restype = wintypes.HMENU
    user32.DeleteMenu.argtypes = [wintypes.HMENU, wintypes.UINT, wintypes.UINT]
    user32.DrawMenuBar.argtypes = [wintypes.HWND]

    ventana = kernel32.GetConsoleWindow()
    # Con True, Windows restaura el menú original de la ventana.
    menu = user32.GetSystemMenu(ventana, not bloquear)
    if bloquear:
        SC_CLOSE = 0xF060  # opción "Cerrar" del menú de la ventana
        user32.DeleteMenu(menu, SC_CLOSE, 0)
    user32.DrawMenuBar(ventana)


def alternar_pantalla_completa():
    """Simula la tecla F11, que entra o sale de pantalla completa."""
    if sys.platform != "win32":
        return

    VK_F11 = 0x7A
    KEYEVENTF_KEYUP = 0x0002
    user32 = ctypes.WinDLL("user32")
    user32.keybd_event(VK_F11, 0, 0, 0)  # pulsar
    user32.keybd_event(VK_F11, 0, KEYEVENTF_KEYUP, 0)  # soltar
    time.sleep(0.3)  # tiempo para que la ventana cambie de tamaño


def main():
    try:
        bloquear_cierre(True)
        alternar_pantalla_completa()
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

        bloquear_cierre(False)
        print(Fore.GREEN + "=" * 50 + Style.RESET_ALL)
        escribir("Tranquilo, es broma 😄", 0.04, Fore.GREEN)
        escribir("No se ha tocado ni robado nada de tu equipo.", 0.02, Fore.GREEN)
        print(Fore.GREEN + "=" * 50 + Style.RESET_ALL)

        print()
        input(Fore.CYAN + "Pulsa ENTER para cerrar..." + Style.RESET_ALL)

    except KeyboardInterrupt:
        print()
        print(Fore.GREEN + "Cerrado." + Style.RESET_ALL)
    finally:
        # Si algo falla a mitad, la ventana no se queda bloqueada.
        bloquear_cierre(False)
        alternar_pantalla_completa()


if __name__ == "__main__":
    main()
