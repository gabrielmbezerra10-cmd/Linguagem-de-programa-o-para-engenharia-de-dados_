import pandas as pd
from task import Task
from utils.logger import monitorar_execucao

class Transformar(Task):

    def __init__(self, caminho):
        super().__init__("Transformar")
        self.caminho = caminho
    @monitorar_execucao
    def executar(self, dados=None):

        df = dados.copy()

        # Converter a data
        df["data_venda"] = pd.to_datetime(
            df["data_venda"], errors="coerce"
        )

        # Converter campos numéricos
        colunas_numericas = [
            "quantidade",
            "preco_unitario",
            "custo_unitario",
            "percentual_desconto"
        ]

        for coluna in colunas_numericas:
            df[coluna] = pd.to_numeric(
                df[coluna], errors="coerce"
            )

        # Remover registros nulos essenciais
        df = df.dropna(
            subset=[
                "id_venda",
                "data_venda",
                "id_produto",
                "produto",
                "categoria",
                "canal_venda"
            ] + colunas_numericas
        )

        # Selecionar apenas vendas concluídas
        df = df[df["status_venda"] == "concluida"]

        # Validar valores
        df = df[
            (df["quantidade"] > 0) &
            (df["preco_unitario"] > 0) &
            (df["custo_unitario"] >= 0) &
            (df["percentual_desconto"].between(0, 1))
        ].copy()

        # Remover vendas duplicadas
        df = df.drop_duplicates(subset=["id_venda"])

        # Calcular faturamento bruto
        df["faturamento_bruto"] = (
            df["quantidade"] * df["preco_unitario"]
        ).round(2)

        # Calcular desconto
        df["valor_desconto"] = (
            df["faturamento_bruto"] *
            df["percentual_desconto"]
        ).round(2)

        # Calcular faturamento líquido
        df["faturamento_liquido"] = (
            df["faturamento_bruto"] -
            df["valor_desconto"]
        ).round(2)

        # Calcular custo total
        df["custo_total"] = (
            df["quantidade"] * df["custo_unitario"]
        ).round(2)

        # Calcular lucro bruto
        df["lucro_bruto"] = (
            df["faturamento_liquido"] -
            df["custo_total"]
        ).round(2)

        # Criar coluna ano/mês
        df["ano_mes"] = (
            df["data_venda"].dt.strftime("%Y-%m")
        )

        if df.empty:
            raise ValueError("Nenhuma venda válida após tratamento.")

        # Salvar dados intermediários
        df.to_csv(self.caminho, index=False)

        print(f"Registros transformados: {len(df)}")

        return df