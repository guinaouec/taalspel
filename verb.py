import toml

class Verb:
    def __init__(self, infinitive, english, auxiliary="hebben"):
        self.infinitive = infinitive.lower()
        self.english = english  # English translation
        self.auxiliary = auxiliary  # default auxiliary (hebben/zijn)

    # --- Stem (ik-form) ---
    def stem(self):
        if self.infinitive.endswith("en"):
            base = self.infinitive[:-2]  # remove -en
        else:
            base = self.infinitive

        # spelling adjustments (simplified)
        if len(base) > 1 and base[-1] in "ptkfschx" and base[-2] in "aeiou":
            if base[-2] in "aoe":
                base = base[:-2] + base[-2]*2 + base[-1]
        return base

    # --- Present tense ---
    def present(self, pronoun):
        stem = self.stem()
        if pronoun == "ik":
            return stem
        elif pronoun in ["je", "jij", "u", "hij", "zij"]:
            return stem + "t"
        elif pronoun in ["we", "wij", "jullie", "zij"]:
            return self.infinitive
        else:
            raise ValueError("Unknown pronoun")

    # --- Imperative ---
    def imperative(self, pronoun=None):
        return self.stem()

    # --- Past tense (preterite) ---
    def past(self, pronoun):
        stem = self.stem()
        if stem[-1] in "tkfschpx":
            ending_sg, ending_pl = "te", "ten"
        else:
            ending_sg, ending_pl = "de", "den"

        if pronoun in ["ik", "je", "jij", "u", "hij", "zij"]:
            return stem + ending_sg
        elif pronoun in ["we", "wij", "jullie", "zij"]:
            return stem + ending_pl
        else:
            raise ValueError("Unknown pronoun")

    # --- Past participle (ge-...-d/t) ---
    def past_participle(self):
        stem = self.stem()
        if stem[-1] in "tkfschpx":
            return "ge" + stem + "t"
        else:
            return "ge" + stem + "d"

    # --- Present perfect ---
    def present_perfect(self, pronoun):
        aux = self.auxiliary_forms[pronoun]
        return f"{aux} {self.past_participle()}"

    # --- Past perfect ---
    def past_perfect(self, pronoun):
        aux_map = {
            "ik": "had" if self.auxiliary == "hebben" else "was",
            "je": "had" if self.auxiliary == "hebben" else "was",
            "jij": "had" if self.auxiliary == "hebben" else "was",
            "u": "had" if self.auxiliary == "hebben" else "was",
            "hij": "had" if self.auxiliary == "hebben" else "was",
            "zij": "had" if self.auxiliary == "hebben" else "was",
            "we": "hadden" if self.auxiliary == "hebben" else "waren",
            "wij": "hadden" if self.auxiliary == "hebben" else "waren",
            "jullie": "hadden" if self.auxiliary == "hebben" else "waren",
            "zij": "hadden" if self.auxiliary == "hebben" else "waren",
        }
        return f"{aux_map[pronoun]} {self.past_participle()}"

    # --- Future ---
    def future(self, pronoun):
        aux_map = {
            "ik": "zal",
            "je": "zal",
            "jij": "zal",
            "u": "zal",
            "hij": "zal",
            "zij": "zal",
            "we": "zullen",
            "wij": "zullen",
            "jullie": "zullen",
            "zij": "zullen",
        }
        return f"{aux_map[pronoun]} {self.infinitive}"

    # --- Future perfect ---
    def future_perfect(self, pronoun):
        aux_map = {
            "ik": "zal",
            "je": "zal",
            "jij": "zal",
            "u": "zal",
            "hij": "zal",
            "zij": "zal",
            "we": "zullen",
            "wij": "zullen",
            "jullie": "zullen",
            "zij": "zullen",
        }
        return f"{aux_map[pronoun]} {self.auxiliary} {self.past_participle()}"

    # --- Auxiliary forms ---
    @property
    def auxiliary_forms(self):
        if self.auxiliary == "hebben":
            return {
                "ik": "heb",
                "je": "hebt",
                "jij": "hebt",
                "u": "heeft",
                "hij": "heeft",
                "zij": "heeft",
                "we": "hebben",
                "wij": "hebben",
                "jullie": "hebben",
                "zij": "hebben",
            }
        elif self.auxiliary == "zijn":
            return {
                "ik": "ben",
                "je": "bent",
                "jij": "bent",
                "u": "bent",
                "hij": "is",
                "zij": "is",
                "we": "zijn",
                "wij": "zijn",
                "jullie": "zijn",
                "zij": "zijn",
            }
        else:
            raise ValueError("Unknown auxiliary")


class IrregularVerb(Verb):
    def __init__(self, infinitive, english, auxiliary="hebben", custom_forms=None):
        super().__init__(infinitive, english, auxiliary)
        self.custom_forms = custom_forms or {}

    def past_participle(self):
        return self.custom_forms.get("past_participle", super().past_participle())

    def present(self, pronoun):
        if "present" in self.custom_forms and pronoun in self.custom_forms["present"]:
            return self.custom_forms["present"][pronoun]
        return super().present(pronoun)

    def past(self, pronoun):
        if "past" in self.custom_forms and pronoun in self.custom_forms["past"]:
            return self.custom_forms["past"][pronoun]
        return super().past(pronoun)

    def present_perfect(self, pronoun):
        if "present_perfect" in self.custom_forms and pronoun in self.custom_forms["present_perfect"]:
            return self.custom_forms["present_perfect"][pronoun]
        return super().present_perfect(pronoun)

    def past_perfect(self, pronoun):
        if "past_perfect" in self.custom_forms and pronoun in self.custom_forms["past_perfect"]:
            return self.custom_forms["past_perfect"][pronoun]
        return super().past_perfect(pronoun)


class SeparableVerb(Verb):
    def __init__(self, prefix, base_verb: Verb):
        self.prefix = prefix
        self.base_verb = base_verb
        super().__init__(prefix + base_verb.infinitive, base_verb.english, base_verb.auxiliary)

    # In present tense, separable verbs split: ik maak ... klaar
    def present(self, pronoun):
        return f"{self.base_verb.present(pronoun)} {self.prefix}"

    def imperative(self, pronoun=None):
        return f"{self.base_verb.imperative()} {self.prefix}"

    def past_participle(self):
        return self.prefix + self.base_verb.past_participle()

    def present_perfect(self, pronoun):
        return f"{self.auxiliary_forms[pronoun]} {self.past_participle()}"


# Load verbs from TOML
def load_verbs(toml_file):
    data = toml.load(toml_file)
    verbs = []
    for key, vdata in data.items():
        en = vdata.get("en")
        aux = vdata.get("auxiliary", "hebben")
        past_part = vdata.get("past_participle")

        if past_part:
            verbs.append(IrregularVerb(key, en, auxiliary=aux, custom_forms={"past_participle": past_part}))
        else:
            verbs.append(Verb(key, en, auxiliary=aux))
    return verbs

if __name__ == "__main__":
    # ---------------- Example usage ----------------
    werken = Verb("werken", "to work")
    klaarmaken = SeparableVerb("klaar", Verb("maken", "to make"))

    print("Stem:", werken.stem())
    print("Ik (present):", werken.present("ik"))
    print("Hij (present):", werken.present("hij"))
    print("Ik (past):", werken.past("ik"))
    print("Participle:", werken.past_participle())
    print("Ik (present perfect):", werken.present_perfect("ik"))

    print("Separable present (ik):", klaarmaken.present("ik"))  # ik maak klaar
    print("Separable participle:", klaarmaken.past_participle())  # klaargemaakt
    print("Separable present perfect:", klaarmaken.present_perfect("ik"))  # heb klaargemaakt