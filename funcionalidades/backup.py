import os
import shutil
from datetime import datetime


def realizar_backup(origem, destino):

    if not os.path.exists(origem):
        raise Exception("A pasta de origem não existe.")

    data_hora = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    nome_backup = f"Backup_{data_hora}"

    pasta_backup = os.path.join(destino, nome_backup)

    shutil.copytree(origem, pasta_backup)

    return pasta_backup