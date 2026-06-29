import re
from rapidfuzz import fuzz
from app.database.repositories.medicines_repository import MedicineRepository


def normalize(text: str):

    text = text.lower()

    text = text.replace("$", "")

    text = text.replace("mg", "")

    text = text.replace("ml", "")

    text = text.replace("/", " ")

    text = re.sub(r"\s+", " ", text)

    return text.strip()


class MedicineResolver:

    def __init__(self):

        self.repo = MedicineRepository()

        self.cache = []

    async def load_cache(self):

        medicines = await self.repo.get_all()

        self.cache = []

        for medicine in medicines:

            search_strings = set()

            search_strings.add(medicine["brand_name"])

            search_strings.add(medicine["generic_name"])

            search_strings.add(medicine["search_text"])

            for alias in medicine.get("aliases", []):

                search_strings.add(alias)

            for term in medicine.get("search_terms", []):

                search_strings.add(term)

            self.cache.append(
                {
                    "document": medicine,
                    "display_name": medicine["brand_name"],
                    "search_strings": list(search_strings),
                }
            )

    def get_candidates_data(self, query: str, threshold: int = 75):

        query = normalize(query)

        candidates = []

        for medicine in self.cache:

            best_score = 0

            for phrase in medicine["search_strings"]:

                phrase = normalize(phrase)

                score = max(

                    fuzz.WRatio(query, phrase),

                    fuzz.partial_ratio(query, phrase),

                    fuzz.token_sort_ratio(query, phrase),

                    fuzz.token_set_ratio(query, phrase),

                )

                query_numbers = re.findall(r'\b\d+\b', query)
                phrase_numbers = re.findall(r'\b\d+\b', phrase)
                for num in query_numbers:
                    if num not in phrase_numbers:
                        score = 0
                        break

                best_score = max(best_score, score)

            candidates.append(

                {

                    "medicine": medicine["display_name"],

                    "confidence": best_score,

                    "document": medicine["document"],

                }

            )

        candidates.sort(

            key=lambda x: x["confidence"],

            reverse=True,

        )

        return [c for c in candidates if c["confidence"] >= threshold]

    def get_candidates(self, query: str, threshold: int = 75):

        results = self.get_candidates_data(query, threshold)

        return [r["medicine"] for r in results]

    def resolve(self, query: str, threshold: int = 75):

        results = self.get_candidates_data(query, threshold)

        if not results:

            return None

        best = results[0]

        if best["confidence"] >= 90:

            return best["document"]

        else:

            return {
                "clarification": True,
                "options": [
                    r["medicine"]
                    for r in results[:3]
                ]
            }