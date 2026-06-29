from abc import ABC, abstractmethod


class BaseLLM(ABC):

    @abstractmethod
    async def generate_actions(self, message: str, session=None, candidate_medicines: list = None):
        pass

    @abstractmethod
    async def generate(self, prompt: str):
        pass