"""
Broma de "hackeo falso" a pantalla completa, con cuenta atrás de 5 minutos.

Qué hace:
- Abre una ventana a PANTALLA COMPLETA con texto estilo "hacker" y un
  contador que baja desde 05:00.
- Es llamativa e insistente, PERO siempre se puede cerrar:
    * tecla ESC  -> muestra el "es broma" y, al pulsarla otra vez, cierra
    * Alt+F4     -> cierra la ventana directamente
    * Administrador de tareas (Ctrl+Shift+Esc) -> cierra el proceso
- NO captura el teclado, NO bloquea Alt+Tab ni el Administrador de tareas,
  NO se pone siempre-encima, NO toca archivos, no se conecta a nada, no pide
  permisos de administrador y no se instala ni persiste.
- Al terminar la cuenta atrás (o al pulsar ESC) muestra el mensaje de "es broma".

Usa tkinter, que viene incluido con Python en Windows (no hace falta instalar nada).

Para convertirlo en .exe con PyInstaller (desde la terminal, en esta carpeta):
    pip install pyinstaller
    pyinstaller --onefile --windowed --name "Actualizacion_Windows" broma_pantalla.py

El .exe resultante aparecerá en la carpeta "dist".
"""

import random
import tkinter as tk

DURACION = 60  # segundos (5 minutos)

# Líneas iniciales "con guion", en orden.
LINEAS_INTRO = [
    ("Загрузка модуля вторжения v3.7...", "cyan"),
    ("Отключение антивируса... OK", "red"),
    ("Обход брандмауэра системы... OK", "red"),
    ("Получение прав администратора... OK", "red"),
    ("Клонирование профиля пользователя... OK", "red"),
    ("Доступ к веб-камере... OK", "red"),
    ("Чтение сохранённых сообщений... OK", "red"),
    ("Шифрование файлов рабочего стола...", "yellow"),
    ("Отслеживание местоположения устройства...", "yellow"),
    ("Загрузка копии диска на удалённый сервер...", "red"),
    ("Iniciando comprobacion del sistema...", "cyan"),
    ("[ALERTA] Se ha detectado acceso no autorizado.", "red"),
    ("Extrayendo credenciales guardadas... OK", "red"),
    ("Accediendo a datos bancarios... OK", "red"),
    ("Enviando informacion a servidor remoto... OK", "red"),
    ("Conexion establecida con 192.168.147...", "red"),
]

# Líneas de "actividad" que se repiten en bucle para que la pantalla
# parezca viva durante los 5 minutos. Todo es falso.
LINEAS_ACTIVIDAD = [
    "Descifrando contrasenas almacenadas...",
    "Localizando archivos personales...",
    "Comprobando historial de navegacion...",
    "Buscando tarjetas guardadas...",
    "Analizando carpeta de documentos...",
    "Copiando cookies de sesion...",
    "Escaneando unidad C:\\ ...",
    "Recopilando contactos...",
]


def main():
    root = tk.Tk()
    root.title("Actualizacion de seguridad")
    root.configure(bg="black")
    root.attributes("-fullscreen", True)

    estado = {"restante": DURACION, "revelado": False}

    # Zona de "log"
    txt = tk.Text(
        root,
        bg="black",
        bd=0,
        font=("Consolas", 14),
        insertbackground="black",
        highlightthickness=0,
        wrap="word",
    )
    txt.pack(fill="both", expand=True, padx=40, pady=(40, 10))
    txt.tag_config("red", foreground="#ff4444")
    txt.tag_config("yellow", foreground="#ffd633")
    txt.tag_config("cyan", foreground="#33ddff")
    txt.tag_config("green", foreground="#33ff33")
    txt.configure(state="disabled")

    contador = tk.Label(
        root, bg="black", fg="#ff4444", font=("Consolas", 32, "bold")
    )
    contador.pack(pady=(0, 4))

    def add_line(texto, tag="green"):
        txt.configure(state="normal")
        txt.insert("end", texto + "\n", tag)
        txt.see("end")
        txt.configure(state="disabled")

    def intro(i=0):
        if estado["revelado"]:
            return
        if i < len(LINEAS_INTRO):
            texto, color = LINEAS_INTRO[i]
            add_line(texto, color)
            root.after(650, lambda: intro(i + 1))
        else:
            actividad()

    def actividad():
        if estado["revelado"]:
            return
        linea = random.choice(LINEAS_ACTIVIDAD)
        sufijo = random.choice(["", "", " OK", f" [{random.randint(1, 99)}%]"])
        add_line(linea + sufijo, "yellow")
        root.after(random.randint(900, 1800), actividad)

    def tic():
        if estado["revelado"]:
            return
        m, s = divmod(max(estado["restante"], 0), 60)
        contador.config(text=f"{m:02d}:{s:02d}")
        if estado["restante"] <= 0:
            revelar()
            return
        estado["restante"] -= 1
        root.after(1000, tic)

    def revelar():
        estado["revelado"] = True
        txt.configure(state="normal")
        txt.delete("1.0", "end")
        txt.insert("end", "\n\n")
        txt.insert("end", "  Tranquilo, es broma :)\n\n", "green")
        txt.configure(state="disabled")
        contador.config(text="", fg="#33ff33")

    def cerrar(event=None):
        root.destroy()

    def on_escape(event=None):
        if estado["revelado"]:
            cerrar()
        else:
            revelar()

    root.bind("<Escape>", on_escape)
    root.bind("<Return>", lambda e: cerrar() if estado["revelado"] else None)
    root.protocol("WM_DELETE_WINDOW", cerrar)  # Alt+F4 / botón de cerrar

    intro()
    tic()
    root.mainloop()


if __name__ == "__main__":
    main()
