import os
import threading
import time

from groq import AsyncGroq


class GroqKeyManager:

    def __init__(self):

        self.lock = threading.Lock()

        self.keys = []

        i = 1

        while True:

            key = os.getenv(f"GROQ_API_KEY_{i}")

            if not key:
                break

            self.keys.append(
                {
                    "key": key,
                    "client": AsyncGroq(api_key=key),
                    "cooldown_until": 0,
                }
            )

            i += 1

        if not self.keys:
            raise Exception("No Groq API keys found.")

        self.index = 0

    def get_client(self):

        with self.lock:

            now = time.time()

            for _ in range(len(self.keys)):

                item = self.keys[self.index]

                self.index = (self.index + 1) % len(self.keys)

                if item["cooldown_until"] <= now:
                    return item

            raise Exception("All Groq API keys are on cooldown.")

    def mark_cooldown(
        self,
        api_key: str,
        seconds: int = 60,
    ):

        with self.lock:

            for item in self.keys:

                if item["key"] == api_key:

                    item["cooldown_until"] = time.time() + seconds

                    break