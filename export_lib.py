from ruamel.yaml import YAML

yaml = YAML()
data = {
    "herhalen": {"en": "repeat", "fr": "répéter", "hoofdstuk": "1.1", "category": "verb"},
    "horen": {"en": "hear", "fr": "entendre", "hoofdstuk": "1.1", "category": "verb"},
}

with open('output.yaml', 'w', encoding='utf-8') as file:
    yaml.dump(data, file)
