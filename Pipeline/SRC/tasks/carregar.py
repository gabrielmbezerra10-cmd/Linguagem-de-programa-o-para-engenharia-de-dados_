from task import Task
from utils.logger import monitorar_execucao

class Carregar(Task):
    
    def __init__(self, caminho):
        super().__init__("Carregar")
        self.caminho = caminho
    @monitorar_execucao    
    def executar(self, dados = None):

        df = dados.groupby(
            [
                "ano_mes",
                "id_produto",
                "produto",
                "categoria",
                "canal_venda"
            ],
            as_index=False
        ).agg(
            total_vendas = ("id_venda", "nunique"),
            quantidade_vendida = ("quantidade", "sum"),
            faturamento_bruto = ("faturamento_bruto", "sum"),
            total_desconto = ("valor_desconto", "sum"),
            faturamento_liquido = ("faturamento_liquido", "sum"),
            custo_total = ("custo_total", "sum"),
            lucro_bruto = ("lucro_bruto", "sum")
        )

        # Calculo do Tícket Médio
        df["ticket_medio"] = (
            df["faturamento_liquido"] / df["quantidade_vendida"]
        ).round(2)

        # Calculo Margem Bruta
        df["margem_bruta"] = (
            df["lucro_bruto"] / df["faturamento_liquido"]
        ).round(2)

        # Carregamento final

        df.to_csv(self.caminho, index=False, float_format="%.2f")
        
        print(f"Carregando dados para o destino: {self.caminho}")

        return df