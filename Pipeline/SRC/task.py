from abc import ABC, abstractmethod

class Task(ABC):

    def __init__(self, nome):
        self.nome = nome

    @abstractmethod
    def executar(self, dados = None):
        pass