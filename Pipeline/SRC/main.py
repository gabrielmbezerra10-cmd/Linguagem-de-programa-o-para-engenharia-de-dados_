from pathlib import Path

from pipeline import Pipeline
from tasks.extrair import Extrair
from tasks.transformar import Transformar
from tasks.carregar import Carregar


BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"


def main():

    pipeline = Pipeline()

    pipeline.adicionar_tarefa(
        Extrair(DATA_DIR / "input.csv")
    )

    pipeline.adicionar_tarefa(
        Transformar(DATA_DIR / "stage.csv")
    )

    pipeline.adicionar_tarefa(
        Carregar(DATA_DIR / "output.csv")
    )

    pipeline.executar()


if __name__ == "__main__":
    main()