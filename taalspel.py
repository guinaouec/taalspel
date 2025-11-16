import sys
import random
import json
import numpy as np
from PySide6.QtWidgets import QApplication, QMainWindow, QMessageBox
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader

#%%
verbs_dictionary = {
    "herhalen": "repeat",
    "horen": "hear",
    "kijken": "look",
    "kiezen": "choose",
    "lezen": "read",
    "luisteren naar": "listen to",
    "praten met, over": "talk to, about",
    "schrijven": "write",
    "spreken met, over": "speak to, about",
    "typen": "type",
    "zeggen": "say",
    "zoeken": "find",

    "zijn": "be",
    "heten": "be called",
    "kunnen": "can",
    "komen uit": "come from",
    "wonen in": "live in",
    "gebruiken": "use",
    "maak": "make",

    "controleren": "check",
    "krijgen": "get",
    "oefenen": "practice",
    "spellen": "spell",
    "studeren": "study",
    "vertellen over": "talk about",
    "vragen": "ask",
    "werken": "work",
    "doen": "do",
    "hebben": "have",
    "zien": "see",

    "beginnen met": "start with",
    "helpen": "help",
    "jarig zijn": "have a birthday",
    "nodig hebben": "need",
    "starten": "start",
    "tellen": "count",
    "weten": "know",
    "willen": "want",
    "geboren zijn": "be born",
    "kunnen": "can",
    "geven": "give",

    "drinken": "drink",
    "fietsen": "cycle",
    "gaan + infinitief": "to be going to + infinitive",
    "gaan naar": "go to",
    "lunchen": "have lunch",
    "sluiten": "close",
    "sporten": "play a sport, exercice",
    "zullen": "shall, will",
    "afgelopen zijn": "be over, be finished",
    "gesloten zijn": "be closed",
    "dicht/open gaan om": "close/open at",
    "dicht/open zijn van ... tot ...": "be close/open from ... to ...",
    "tijd hebben": "have time",
    "zin hebben in": "feel like (doing something)",

    "afspreken": "make an appointment",
    "beloven": "promise",
    "dansen": "dance",
    "eten": "eat",
    "kunnen": "can, be able to",
    "leren": "learn",
    "moeten": "must, have to",
    "mogen": "may, be allowed to",
    "overleggen": "discuss",
    "plannen": "plan",
    "reageren op": "react to",
    "reserveren": "reserve",
    "roken": "smoke",
    "vergaderen": "meet, have a meeting",
    "verzetten": "postpone; reschedule",
    "willen": "want to",
    "zingen": "sing",
    "zullen": "shall, will",
    "een afspraak maken": "make an appointment",
    "een afspraak verzetten": "reschedule an appointment",
    "een voorstel doen": "suggest; make a proposal",
    "iets graag willen": "would like something",
    "vrij zijn": "be free (of time)",

    "bellen met": "call (on the phone) with",
    "bestellen": "order",
    "betalen": "pay",
    "nemen": "take",
    "pinnen": "pay with a debit card",
    "een keuze maken": "make a choice",
    "lekker vinden": "like (something)",
    "uit eten gaan": "go out to eat",

    "houden van": "love, like (something)",
    "kennen": "know (a person, place, or thing)",
    "klinken": "sound (like)",
    "lusten": "like (food or drink)",
    "ontbijten": "have breakfast",
    "smaken": "taste (like)",
    "veranderen": "change",
    "vergelijken (met)": "compare (with/to)",
    "verwijderen": "remove",
    "een weekendje weg gaan/zijn": "go/be away for the weekend",
    "aan het einde van": "at the end of",

    "bakken": "fry",
    "koken": "cook",
    "kopen": "buy",
    "pakken": "take; get",
    "roeren": "stir",
    "serveren": "serve",
    "snijden": "cut",
    "vinden": "find",
    "wachten": "wait",
    "boddschappen doen": "do the grocery shopping",
    "een boodschappenlijstje maken": "make a shopping list",
    "in de aanbieding zijn": "be on sale",

    "delen": "share",
    "kosten": "cost",
    "roepen": "shout",
    "staan": "stand",
    "sturen": "send",
    "verkopen": "sell",
    "winnen": "win",
    "worden": "become",
    "zitten": "sit",
    "een gesprek voeren": "have a conversation",
    "te koop": "for sale",
    "het verschil tussen A en B": "the difference between A and B",
    "van goede/slechte kwaliteit zijn": "be of good/bad quality",

    "bedoelen": "mean (to say)",
    "gaan over": "be about",
    "lopen": "walk",
    "noemen": "name (call)",
    "openen": "open",
    "spelen": "play",
    "aan het begin van": "at the beginning of",
    "naar huis gaan": "go home",
    "het huishouden doen": "do the housekeeping",
    "het ontbijt maken": "make breakfast",
    "de rest van": "the rest of",
    "naar de stad gaan": "go into town",
    "in de stad zijn": "be in town",
    "thuis zijn": "be home",
    "tijd kosten": "take time",

    "ontmoeten": "meet (for the first time)",
    "organiseren": "organize",
    "scheiden": "get a divorce",
    "gescheiden zijn": "be divorced",
    "trouwen": "marry",
    "getrouwd zijn": "be married",
    "overlijden": "pass away",
    "overlden zijn": "be deceased",

    "bezoeken": "visit",
    "volgen": "follow",
    "zitten": "sit",

    "bewegen": "move",
    "brengen": "bring",
    "dragen": "wear; carry",
    "huilen": "cry",
    "lachen": "laugh",
    "voelen": "feel",
    "gegaan zijn": "have gone",
    "vallen zijn": "have fallen",
    "gebeurd zijn": "have happened",
    "gedaan hebben": "have done",
    "gedronken hebben": "have drunk",
    "gegeten hebben": "have eaten",
    "gehad hebben": "have had",
    "gemaakt hebben": "have made",
    "geslapen hebben": "have slept",
    "gewerkt hebben": "have worked",
    "last hebben (van)": "to be bothered (by)",
    "verkouden zijn": "to have a cold",

    "verhuizen": "move (house)",
    "vertrekken": "leave (for a trip)",
    "gekregen hebben": "have received",
    "verlopen zijn": "have expired",
    "een feest geven": "throw a party",
    "een kind krijgen": "have a child",
    "een iutnodiging sturen of krijgen": "send or receive an invitation",
    "op vakantie gaan": "go on vacation",
}

special_verbs_dictionary = {
    "opschrijven": "write down",
    "meegaan": "go along; come along",
    "toevoegen": "add (to)",
    "meenemen": "take along",
    "opstaan": "get up",
    "schoonmaken": "clean up",
    "eruitzien": "look + adjective",
    "samenwonen": "live together",
    "verdergaan": "continue (with)",
    "aankomen": "arrive (at)",
    "uitstappen": "to get out",
    "rust houden": "take a break",
    "terugkomen": "come back (to)",
    "terugvinden": "find back (to)",
    "aanvragen": "apply for",
    "doorgeven": "let (sb) know; pass on (to)",
    "uitnodigen": "invite (to)",
}

#%%
nouns_dictionary = {
    "de bladzijde": "the page",
    "de cursist": "the teacher",
    "de docent": "the student",
    "de dubbele punt": "the colon",
    "de komma": "the comma",
    "de les": "the lesson",
    "de oefening": "the exercise",
    "de pagina": "the page",
    "de punt": "the dot",
    "de taal": "the language",
    "de tekst": "the text",
    "de vraag": "the question",
    "de zin": "the sentence",
    "het antwoord": "the answer",
    "het boek": "the book",
    "het bord": "the board",
    "het hoofdstuk": "the chapter",
    "het plaatje": "the picture",
    "het uitroepteken": "the exclamation mark",
    "het vraagteken": "the question mark",
    "het woord": "the word",

    "de naam": "the name",
    "de achternaam": "the last name",
    "de roepnaam": "the nick name",
    "de voornaam": "the first name",
    "de nationaliteit": "the nationality",
    "het land": "the country",
    "het land van herkomst": "the country of origin",
    "de Nederlander": "the Dutch person",
    "de stad": "the city",
    "de taal": "the language",
    "de moedertaal": "the mother tongue",
    "de woonplaats": "the place of residence",
    "het Nederlands": "the Dutch language",
    "het voorbeeld": "the example",

    "de broer": "the brother",
    "de collega": "the colleague",
    "de cursus": "the course",
    "de familie": "the family",
    "de huisgenoot": "the housemate",
    "de maand": "the month",
    "de man": " the man; husband",
    "de moeder": "the mother",
    "de ouder": "the parent",
    "de student": "the student",
    "de studie": "the study",
    "de vader": "the father",
    "de vriend": "the friend",
    "de vriendin": "the girlfriend",
    "de vrouw": "the woman; wife",
    "de zoon": "the son",
    "de zus": "the sister",
    "het bedrijf": "the company",
    "het gezin": "the family",
    "het huis": "the house",
    "het kind": "the child",
    "het studentenhuis": "the student house",

    "de balie": "the desk",
    "de dag": "the day",
    "de datum": "the date",
    "de geboortedatum": "the date of birth",
    "de startdatum": "the start date",
    "de leeftijd": "the age",
    "de plaats": "the place",
    "de postcode": "the postal code",
    "de secretaresse": "the secretary",
    "de straat": "the street",
    "de verjaardag": "the birthday",
    "het adres": "the address",
    "het formulier": "the form",
    "het inschrijfformulier": "the registration form",
    "het getal": "the number",
    "het jaar": "the year",
    "het geboortejaar": "the year of birth",
    "het nummer": "the number",

    "de afspraak": "the appointment",
    "de agenda": "the diary",
    "de avond": "the evening",
    "de film": "the film",
    "de medewerker": "the employee",
    "de baliemedewerker": "the desk clerk",
    "de middag": "the afternoon",
    "de ochtend": "the morning",
    "de school": "the school",
    "de sport": "the sport",
    "de tijd": "the time",
    "de week": "the week",
    "het café": "the bar; café; pub",
    "het centrum": "the center",
    "het deel": "the part",
    "het ding": "the thing",
    "het huiswerk": "the homework",
    "het idee": "the idea",
    "het plan": "the plan",
    "het uur": "the hour",
    "het weekend": "the weekend",

    "de deadline": "the deadline",
    "de planning": "the planning",
    "de toekomst": "the future",
    "de vergadering": "the meeting",
    "het overleg": "the consultation; discussion",
    "het team": "the team",
    "het verschil": "the difference",
    "het voorstel": "the proposal",

    "de deur": "the door",
    "de foto": "the photo",
    "de groente": "the vegetable",
    "de herfst": "the autumn",
    "de menukaart": "the menu",
    "de klant": "the customer",
    "de lente": "the spring",
    "de lepel": "the spoon",
    "de ober": "the waiter",
    "de persoon": "the person",
    "de rekening": "the bill",
    "de salade": "the salad",
    "de tafel": "the table",
    "de vis": "the fish",
    "de vork": "the fork",
    "de wijn": "the wine",
    "de winter": "the winter",
    "de zomer": "the summer",
    "het biertje": "the beer",
    "het bord": "the plate",
    "het drankje": "the drink",
    "het eetcafé": "the restaurant; café",
    "het eten": "the food",
    "het fruit": "the fruit",
    "het gerecht": "the dish",
    "het voorgerecht": "the starter",
    "het hoofdgerecht": "the main course",
    "het nagerecht": "the dessert",
    "het glas": "the glass",
    "het kopje": "the cup",
    "het mes": "the knife",
    "het najaar": "the autumn",
    "het restaurant": "the restaurant",
    "het seizoen": "the season",
    "het servet": "the napkin",
    "het toetje": "the dessert",
    "het vlees": "the meat",
    "het voorjaar": "the spring",
    "het woordenboek": "the dictionary",

    "de boodschap": "the purchase (groceries, shopping)",
    "de helft": "the half",
    "de kassa": "the cash register",
    "de korting": "the discount",
    "de markt": "the market",
    "de pan": "the pan",
    "de prijs": "the price",
    "de supermarkt": "the supermarket",
    "de tomaat": "the tomato",
    "de ui": "the onion",
    "de winkel": "the shop",
    "het bonnetje": "the receipt",
    "het feest": "the party",
    "het gesprek": "the conversation",
    "het lijstje": "the list",
    "het recept": "the recipe",
    "tasje": "the bag",
    "het wagentje": "the cart",
    "het water": "the water",
    "het winkelwagentje": "the shopping cart",
    
    "de bakker": "the baker",
    "de bezorger": "the delivery person",
    "de dochter": "the daughter",
    "de fles": "the bottle",
    "de informatie": "the information",
    "de jurk": "the dress",
    "de kleren": "the clothes",
    "de liter": "the liter",
    "de pinpas": "the debit card",
    "de schoen": "the shoe",
    "de slager": "the butcher",
    "de stoel": "the chair",
    "de verkoper": "the salesperson",
    "de kosten": "the costs",
    "de verdendkosten": "the shipping costs",
    "het apparaat": "the appliance",
    "het atrikel": "the article",
    "het briefje van tien": "the ten-euro note",
    "het geld": "the money",
    "het kleingeld": "small change",
    "het wisselgeld": "the change",
    "het meisje": "the girl",
    "het meubel": "the piece of furniture",
    "het speelgoed": "the toy",

    "de bioscoop": "the cinema",
    "de buur": "the neighbor",
    "de fiets": "the bike",
    "de groep": "the group",
    "de kantine": "the canteen",
    "de krant": "the newspaper",
    "de muziek": "the music",
    "de pauze": "the break",
    "het concert": "the concert",
    "het kantoor": "the office",
    "het kwartier": "quarter of an hour",
    "het nieuws": "the news",
    "het verhaal": "the story",
    "het werk": "the work",

    "de baard": "the beard",
    "de bril": "the glasses",
    "de gast": "the guest",
    "de krul": "the curl",
    "de mens": "the person",
    "de neef": "cousin (m); nephew",
    "de nicht": "cousin (f); niece",
    "de oma": "the grandmother",
    "de oom": "the uncle",
    "de opa": "the grandfather",
    "de relatie": "the relationship",
    "de snor": "the moustache",
    "de taart": "the pie; cake",
    "de tante": "the aunt",
    "de verrassing": "the surprise",
    "het haar": "the hair",
    "het kleinkind": "the grandchild",
    "het oog": "the eye",

    "de auto": "the car",
    "de begane grond": "the ground floor",
    "de boot": "the boat",
    "de bus": "the bus",
    "de bushalte": "the bus stop",
    "de hulp": "the help",
    "de kamer": "the room",
    "de keuze": "the choice",
    "de lift": "the lift",
    "de lijn": "the line",
    "de parkeerplaats": "the parking lot",
    "de reactie": "the reaction",
    "de reis": "the trip",
    "de richting": "the direction",
    "de route": "the route",
    "de snelweg": "the highway",
    "de tram": "the tram",
    "de trap": "the stairs",
    "de trein": "the train",
    "de universiteit": "the university",
    "de verdieping": "the floor (of a building)",
    "de weg": "the road",
    "de straat": "the street",
    "het advies": "the advice",
    "het bord": "the sign",
    "het centrum": "the center",
    "het openbaar vervoer": "the public transport",
    "het secretariaat": "the secretary's office",
    "het spoor": "the track",
    "het station": "the station",
    "het vliegtuig": "the airplane",
    "het vliegveld": "the airport",

    "de arm": "the arm",
    "de broek": "the pants",
    "de buik": "the stomach; belly",
    "de dokter": "the doctor",
    "de assistent": "the assistant",
    "de gegevens": "the data",
    "de hand": "the hand",
    "de huisarts": "the general practitioner",
    "de keel": "the throat",
    "de klacht": "the complaint",
    "de knie": "the knee",
    "de manier": "the way",
    "de mond": "the mouth",
    "de nek": "the neck",
    "de neus": "the nose",
    "de patiënt": "the patient",
    "de pijn": "the pain",
    "de buikpijn": "the stomach ache",
    "de hoofdpijn": "the headache",
    "de keelpijn": "the sore throat",
    "de spierpijn": "the muscle ache",
    "de pijnstiller": "the painkiller",
    "de reden": "the reason",
    "de rug": "the back",
    "de schouder": "the shoulder",
    "de situatie": "the situation",
    "de teen": "the toe",
    "de vinger": "the finger",
    "de voet": "the foot",
    "het bed": "the bed",
    "het been": "the leg",
    "het gezicht": "the face",
    "het hoofd": "the head",
    "het lichaam": "the body",
    "het medicijn": "the medicine",
    "het oor": "the ear",
    "het spreekuur": "the consultation",
    "het ziekenhuis": "the hospital",

    "de bruiloft": "the wedding",
    "de dood": "the death",
    "de gemeente": "the municipality",
    "de identiteitskaart": "the identity card",
    "de uitnodiging": "the invitation",
    "het document": "the document",
    "het reisdocument": "the travel document",
    "het gemeentehuis": "the town hall",
    "het huwelijk": "the marriage",
    "het loket": "the counter",
    "het moment": "the moment",
    "het paspoort": "the passport",
    "het rijbewijs": "the driver's license",
}   


#%%
adjective_dictionary = {
    "goed": "good",
    "leuk": "nice",
    "Nederlands": "Dutch",
    "groot": "big",
    "half": "half",
    "klein": "small",
    "nieuw": "new",
    "verplicht": "mandatory",

    "elke": "each; every",
    "gezellig": "enjoyable; cozy",
    "heel": "very; whole",
    "iedere": "each; every",
    "slecht": "bad",
    "vast": "fixed; certain",

    "beter": "better",
    "druk": "busy",
    "kort": "short",
    "lang": "long",

    "favoriet": "favorite",
    "lekker": "tasty; good",
    "rood": "red",
    "vegetarisch": "vegetarian",
    "wit": "white",

    "bitter": "bitter",
    "fantastisch": "fantastic",
    "geweldig": "great",
    "koud": "cold",
    "moeilijk": "difficult",
    "mooi": "lovely",
    "typisch": "typical",
    "vers": "fresh",
    "vies": "nasty; dirty",
    "warm": "warm",
    "zacht": "soft",
    "zoet": "sweet",
    "zout": "salty",
    "zuur": "sour",

    "duur": "expensive",
    "goedkoop": "cheap",
    "normaal": "normal",
    "perfect": "perfect",
    "simpel": "simple",
    "snel": "fast",

    "ander": "other",
    "blij": "happy",
    "speciaal": "special",
    "verschillend": "different",

    "belangrijk": "important",
    "laat": "late",
    "saai": "boring",
    "volgende": "next",
    "vrij": "free",

    "blauw": "blue",
    "blond": "blond",
    "donker": "dark",
    "dun": "thin",
    "groen": "green",
    "kaal": "bald",
    "lief": "sweet; kind",
    "slank": "slim",
    "splannend": "exciting",
    "steil": "straight",

    "interessant": "interesting",
    "makkelijk": "easy",
    "verdwaald": "lost",

    "dik": "thick; swollen",
    "misselijk": "nauseous",
    "moe": "tired",
    "ziek": "sick",

    "aardig": "nice; kind",
    "geldig": "valid",
    "relevant": "relevant",
}

#%%
otherwords_dictionary = {
    "correct": "correct",
    "fout": "wrong",
    "goed": "good/right",
    "ja": "yes",
    "juist": "correct",
    "nee": "no",
    "niet": "not",
    "niet correct": "not correct",
    "niet waar": "false",
    "onjuist": "incorrect",
    "waar": "true",
    "wel": "yes (opposite of not)",

    "alleen": "only",
    "de": "the",
    "dus": "so",
    "een": "a/an",
    "een beetje": "a little",
    "elkaar": "each other",
    "en": "and",
    "het": "the (neuter)",
    "hoe": "how",
    "iemand": "someone",
    "ik": "I",
    "je": "you (singular, informal, unstressed)",
    "jij": "you (singular, informal, stressed)",
    "jouw": "your (singular, informal, stressed)",
    "maar": "but",
    "mijn": "my",
    "morgen": "tomorrow",
    "Nederland": "the Netherlands",
    "nog een keer": "once more",
    "nog meer": "(even) more; here; other",
    "nu": "now",
    "of": "or",
    "ook": "also, too",
    "waar": "where",
    "waar ... vandaan?": "where ... from?",
    "wat": "what",
    "welk (welke)": "which",
    "wie": "who",

    "al": "already",
    "allebei": "both",
    "alleen": "only; alone",
    "daarna": "afterwards",
    "Dit is ..., Dat is ...": "This is ..., That is ...",
    "Dit zijn ..., Dat zijn ...": "These are ..., Those are ...",
    "drie": "three",
    "één": "one",
    "geen": "no; none",
    "hij": "he",
    "hoe lang": "how long",
    "hoeveel": "how much/many",
    "iedereen": "everyone",
    "jullie": "you (plural, informal)",
    "meneer": "Sir; Mr.",
    "mevrouw": "Madam; Mrs.",
    "pas": "only just; only",
    "samen": "together",
    "sorry": "sorry",
    "twee": "two",
    "u": "you (singular, formal)",
    "uw": "your (singular, formal)",
    "vier": "four",
    "we": "we",
    "wij": "we (stressed)",
    "ze": "they; she (unstressed)",
    "zij": "they; she (stressed)",
    "zijn (possessief pronomen)": "his",

    "bedankt": "thank you",
    "hoe oud": "how old",
    "meer": "more",
    "vandaag": "today",
    "wanneer": "when",

    "dagelijks": "daily",
    "doordeweeks": "weekly",
    "haar": "her",
    "hier": "here",
    "hoe laat ...?": "what time ...?",
    "nog steeds": "still",
    "op welke dagen ...?": "on which days ...?",
    "'s avonds": "in the evenings",
    "'s morgens": "in the mornings",
    "'s middags": "in the afternoons",
    "'s ochtends": "in the mornings",
    "t/m tot en met": "up to and including",
    "vanavond": "this evening",
    "vanmiddag": "this afternoon",
    "vanmorgen": "this morning",
    "vannacht": "tonight",
    "vanochtend": "this morning",
    "veel": "a lot; many",

    "anders": "otherwise",
    "even": "just; just a moment",
    "hetzelfde": "the same",
    "misschien": "maybe; perhaps",
    "ons": "our",
    "hun": "their",
    "privé": "private",

    "bijna": "almost",
    "bijvoorbeeld": "for example",
    "contant": "cash",
    "zonder": "without",
    "dan": "than",
    "deze": "this; these",
    "dezelfde": "the same",
    "die": "that; those",
    "even ... als": "as ... as",
    "eventueel": "possibly",
    "liever": "rather; preferably",
    "meer": "more",
    "(het) meest": "(the) most",
    "minder": "less",
    "(het) minst": "(the) least",
    "veel": "a lot; many",
    "warrom?": "why?",
    "weinig": "few; little",

    "alles": "everything",
    "gratis": "free",
    "iets": "something",
    "iets anders": "something else",
    "want": "because",
    "zo'n (zo een)": "such a",

    "exclusief": "not included",
    "extra": "extra",
    "heel + adjectief": "very + adjective",
    "maar": "but; only",
    "meteen": "immediately",
    "per stuk": "per piece",
    "precies": "exactly",
    "te + adjectief": "too + adjective",
    "via": "via; by means of",
    "wel eens": "ever",
    "zelf": "self",

    "al jaren": "for years",
    "als": "when; if",
    "altijd": "always",
    "dan": "then",
    "eerder": "earlier",
    "eerste": "first",
    "meestal": "mostly; usually",
    "minimaal": "at least",
    "nooit": "never",
    "ongeveer": "about; approximately",
    "soms": "sometimes",
    "ten slotte": "finally",
    "vaak": "often",
    "vervolgens": "then; afterwards",
    "weer": "again",

    "allerlei": "all kinds of",
    "gelukkig": "fortunately",
    "natuurlijk": "of course",
    "nog niet zo lange": "not that long",
    "straks": "later",
    "zo": "that; so",

    "links": "left",
    "lopend": "walking",
    "rechtdoor": "straight ahead",
    "rechts": "right",
    "te voet": "on foot",
    "ver/ ver weg": "far/ far away",

    "gisteren": "yesterday",
    "eergisteren": "the day before yesterday",
    "hoelang": "how long",
    "iemand anders": "someone else",
    "niet meer": "no longer; not anymore",
    "nog niet": "not yet",
    "nog nooit": "never yet",
    "een tijdje": "for a while",

    "binnenkort": "soon",
    "omdat": "because",
    "terwijl": "while",
    "vooraf": "in advance",
}

#%%
sentences_dictionary = {
    "Wat betekent ... ?": "What does ... mean?",
    "Dat betekent ...": "That means ...",
    "Wat is ... in het Nederlands?": "What is ... in Dutch?",
    "Dat is ...": "That is ...",
    "Ik begrijp het!": "I understand!",
    "Ik begrijp het niet!": "I don't understand!",
    "Ik ben klaar!": "I am finished!",
    "Ik heb een vraag.": "I have a question.",
    "Ik snap het!": "I get it!",
    "Ik snap het niet!": "I don't get it!",
    "Ik weet het niet!": "I don't know!",
    "Ik weet het!": "I know!",

    "Dag!": "Goodbye!",
    "Doeg!": "Bye!",
    "Doei!": "Bye!",
    "Hallo!": "Hello!",
    "Hoi!": "Hi!",
    "Goedemorgen!": "Good morning!",
    "Goedemiddag!": "Good afternoon!",
    "Goedenavond!": "Good evening!",
    "Goedenacht!": "Good night!",
    "Tot ziens!": "See you later!",
    "War leer je in dit hoodfstuck?": "What will you learn in this chapter?",
    "Klaar voor de start!": "Ready, set, go!",
    "Dank je wel.": "Thank you.",
    "Wat leuk!": "How nice!",

    "Let op!": "Note!",
    "Wat kort": "How short!",
    "Wat lang": "How long!",
    "Zeg maar 'jij', hoor!": "Please say 'jij'."
}


#%%

# Add more dictionaries as needed
# Combine all dictionaries into one for easy access 
combined_dictionary = {
    "verba": verbs_dictionary,
    "speciale verba": special_verbs_dictionary,
    "substantieven": nouns_dictionary,
    "adjectieven": adjective_dictionary,
    "andere woorden": otherwords_dictionary,
    "zinnen en vragen": sentences_dictionary
}
# Add more categories as needed

# Load word list with categories and initial probabilities

#%%
class LanguageGame(QMainWindow):
    def __init__(self):
        super().__init__()
        self.load_ui()
        self.selected_categories = set()
        self.current_word = None
        self.translation_direction = "dutch_to_english"
        self.word_list = []
        self.word_probs = None
        self.update_category_selection()
        self.initialize_word_data()
        self.next_question()

    def load_ui(self):
        # Load the UI file
        loader = QUiLoader()
        ui_file_path = "taalspel.ui"  # Make sure this path is correct

        if not QFile.exists(ui_file_path):
            print(f"Error: UI file not found at {ui_file_path}")
            sys.exit(1)  # Exit the program if the file doesn't exist

        ui_file = QFile(ui_file_path)
        if not ui_file.open(QFile.ReadOnly):
            print(f"Error: Could not open {ui_file_path}")
            sys.exit(1)  # Exit if the file cannot be read

        self.ui = loader.load(ui_file, self)
        ui_file.close()
        
        self.ui.answer_input.returnPressed.connect(self.check_answer)
        # self.ui.category_verbs.toggled.connect(self.update_category_selection)
        # self.ui.category_adjectives.toggled.connect(self.update_category_selection)
        # self.ui.swap_language.clicked.connect(self.toggle_language)


    def initialize_word_data(self):
        for category in self.selected_categories:
            self.word_list.extend([(dutchword, englishword) for dutchword, englishword in combined_dictionary[category].items()])
        self.word_probs = np.ones(len(self.word_list))
        self.word_probs /= np.sum(self.word_probs)
        
    def update_category_selection(self):
        self.selected_categories.clear()
        if self.ui.category_verbs.isChecked():
            self.selected_categories.add("verba")
        if self.ui.category_special_verbs.isChecked():
            self.selected_categories.add("speciale verba")
        if self.ui.category_nouns.isChecked():
            self.selected_categories.add("substantieven")
        if self.ui.category_adjectives.isChecked():
            self.selected_categories.add("adjectieven")
        if self.ui.category_other_words.isChecked():
            self.selected_categories.add("andere woorden")
        if self.ui.category_sentences.isChecked():
            self.selected_categories.add("zinnen en vragen")

    def toggle_language(self):
        self.translation_direction = "english_to_dutch" if self.translation_direction == "dutch_to_english" else "dutch_to_english"
        self.next_question()

    def select_word(self):
        
        if not self.word_list:
            QMessageBox.warning(self, "Warning", "No categories selected!")
            return None, None
        
        idx = np.random.choice(np.arange(len(self.word_list)),
                                p=self.word_probs
                               )
        word = self.word_list[idx]
        return word, idx

    def next_question(self):
        word, idx = self.select_word()
        if word:
            self.current_word = word
            self.current_idx = idx
            if self.translation_direction == "dutch_to_english":
                self.ui.word_label.setText(f"Translate '{word[0]}' to English:")
            else:
                self.ui.word_label.setText(f"Translate '{word[1]}' to Dutch:")
        
    def check_answer(self):
        if not self.current_word:
            return
        word = self.current_word
        idx = self.current_idx
        correct_answer = word[1] if self.translation_direction == "dutch_to_english" else word[0]
        
        user_answer = self.ui.answer_input.text().strip().lower()
        if user_answer == correct_answer.lower():
            self.word_probs[idx] *= 0.5  # Decrease probability
            QMessageBox.information(self, "Correct!", "Good job!")
        else:
            self.word_probs[idx] *= 2.0  # Increase probability
            QMessageBox.warning(self, "Wrong!", f"Correct answer: {correct_answer}")
        self.word_probs /= np.sum(self.word_probs)
        self.ui.answer_input.clear()
        self.next_question()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = LanguageGame()
    window.ui.show()
    sys.exit(app.exec())
