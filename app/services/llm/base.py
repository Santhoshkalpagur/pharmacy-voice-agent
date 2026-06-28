from abc import ABC, abstractmethod


class BaseLLM(ABC):

    @abstractmethod
    async def generate_actions(self, message: str, session=None):
        pass