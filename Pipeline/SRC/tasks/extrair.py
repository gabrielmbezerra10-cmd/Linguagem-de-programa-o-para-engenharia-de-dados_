import pandas as pd
from task import Task
from utils.logger import monitorar_execucao


class Extrair(Task):
    def __init__(self, caminho):
        super().__init__("Extrair")
        self.caminho = caminho
    @monitorar_execucao
    def executar(self, dados = None):
        try:
            df = pd.read_csv(self.caminho)
            print(f"Arquivo {self.caminho} carregado com sucesso.")
            return df
        except Exception as e:
            print(f"Erro ao carregar o arquivo {self.caminho}: {e}")
            return None