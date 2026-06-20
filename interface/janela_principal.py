import tkinter as tk
from tkinter import messagebox
from tkinter import simpledialog
from tkinter import filedialog

from funcionalidades.sistema import mostrar_info_sistema
from funcionalidades.organizador import organizar_pasta
from funcionalidades.backup import realizar_backup


def abrir_info_sistema():
    info = mostrar_info_sistema()
    messagebox.showinfo("Informações do Sistema", info)


def abrir_organizador():

    pasta = filedialog.askdirectory(
        title="Selecione uma pasta"
    )

    if not pasta:
        return

    quantidade = organizar_pasta(pasta)

    messagebox.showinfo(
        "Organização Concluída",
        f"{quantidade} arquivos foram organizados."
    )
    
def abrir_backup():

    origem = filedialog.askdirectory(
        title="Selecione a pasta de origem"
    )

    if not origem:
        return

    destino = filedialog.askdirectory(
        title="Selecione a pasta de destino"
    )

    if not destino:
        return

    try:

        pasta_backup = realizar_backup(
            origem,
            destino
        )

        messagebox.showinfo(
            "Backup Concluído",
            f"Backup criado com sucesso!\n\n{pasta_backup}"
        )

    except Exception as erro:

        messagebox.showerror(
            "Erro",
            str(erro)
        )


def iniciar():

    janela = tk.Tk()
    janela.title("Central de Automação para Windows")
    janela.geometry("500x450")
    janela.resizable(False, False)

    titulo = tk.Label(
        janela,
        text="Central de Automação para Windows",
        font=("Arial", 16, "bold")
    )
    titulo.pack(pady=20)

    btn_info = tk.Button(
        janela,
        text="Informações do Sistema",
        width=30,
        height=2,
        command=abrir_info_sistema
    )
    btn_info.pack(pady=30)

    
    btn_organizar = tk.Button(
        janela,
        text="Organizar Arquivos",
        width=30,
        height=2,
        command=abrir_organizador
    )
    btn_organizar.pack(pady=30)

    btn_backup = tk.Button(
        janela,
        text="Backup",
        width=30,
        height=2,
        command=abrir_backup
    )
    btn_backup.pack(pady=30)

    janela.mainloop()