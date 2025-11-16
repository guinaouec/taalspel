import toml
import random

class Word:
    def __init__(self, nl, en, word_type):
        self.nl = nl
        self.en = en
        self.word_type = word_type
        self.correct_count = 0
        self.prob_weight = 1.0  # higher = more likely to appear again

    def __repr__(self):
        return f"{self.word_type.capitalize()}({self.nl} = {self.en})"


class Verb(Word):
    def __init__(self, nl, en):
        super().__init__(nl, en, "verb")


class Noun(Word):
    def __init__(self, nl, en, article):
        super().__init__(nl, en, "noun")
        self.article = article

    def plural(self):
        """Simple Dutch pluralization rules."""
        if self.nl.endswith("el") or self.nl.endswith("er") or self.nl.endswith("en"):
            return self.nl + "s"
        elif self.nl.endswith("f"):
            return self.nl[:-1] + "ven"
        elif self.nl.endswith("s") or self.nl.endswith("x"):
            return self.nl + "en"
        else:
            return self.nl + "en"


class Adjective(Word):
    def __init__(self, nl, en):
        super().__init__(nl, en, "adjective")


class Collocation(Word):
    def __init__(self, nl, en):
        super().__init__(nl, en, "collocation")


class OtherWord(Word):
    def __init__(self, nl, en):
        super().__init__(nl, en, "other")


def load_vocabulary(toml_path):
    data = toml.load(toml_path)
    words = []

    for nl, en in data.get("verbs", {}).items():
        words.append(Verb(nl, en))
    for nl, info in data.get("nouns", {}).items():
        words.append(Noun(nl, info["en"], info["article"]))
    for nl, en in data.get("adjectives", {}).items():
        words.append(Adjective(nl, en))
    for nl, en in data.get("collocations", {}).items():
        words.append(Collocation(nl, en))
    for nl, en in data.get("other_words", {}).items():
        words.append(OtherWord(nl, en))

    return words
