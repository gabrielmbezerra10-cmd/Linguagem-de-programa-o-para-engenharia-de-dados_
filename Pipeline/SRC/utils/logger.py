import logging
import time

from functools import wraps
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[2]
LOG_DIR = BASE_DIR / "logs"

LOG_DIR.mkdir(exist_ok=True)

logging.basicConfig(
    filename=str(LOG_DIR / "execucao.log"),
    level=logging.INFO,
    format="[%(asctime)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    encoding="utf-8"
)


def monitorar_execucao(func):

    @wraps(func)
    def wrapper(self, *args, **kwargs):

        inicio = time.perf_counter()

        try:

            resultado = func(self, *args, **kwargs)

            tempo = time.perf_counter() - inicio

            logging.info(
                f"{self.nome}: OK - {tempo:.3f}s"
            )

            return resultado

        except Exception as erro:

            tempo = time.perf_counter() - inicio

            logging.exception(
                f"{self.nome}: ERRO - "
                f"{tempo:.3f}s - {erro}"
            )

            raise

    return wrapper