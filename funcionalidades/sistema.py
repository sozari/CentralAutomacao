import platform
import os


def mostrar_info_sistema():

    sistema = platform.system()
    versao = platform.release()
    arquitetura = platform.machine()
    usuario = os.getlogin()

    return f"""
Sistema: {sistema}
Versão: {versao}
Arquitetura: {arquitetura}
Usuário: {usuario}
"""