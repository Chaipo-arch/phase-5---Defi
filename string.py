import re
import unicodedata
def nombreCharMessage(message :str):
    return len(message.replace(" ",""))

print(nombreCharMessage("Bonjour le monde !"))


def Bonjour(prenom : str):
    return "Bonjour "+prenom.title()

print(Bonjour("jean-pierre"))


def isFinishingPointExclamation(phrase: str):
    return phrase[len(phrase)-1] == '!'



print(isFinishingPointExclamation("hello !"))

def reverse_phrase(french_phrase: str):
    phrase_reversed =""
    for i in reversed(french_phrase.split()):
        phrase_reversed = phrase_reversed + i + " "
    return phrase_reversed

print(reverse_phrase("je mange une pomme"))

def analyse_occurences(texte: str, letter : chr):
    return texte.count(letter)

print(analyse_occurences("Cas dfmskdj,gfsasasasasasaaxfrzgezefsdgsfg:f,gmùezrldml,fsmf,eù","a"))

def to_camel_case(text:str):
    parts = text.split("_")
    return parts[0] + "".join(word.capitalize() for word in parts[1:])

print(to_camel_case("user_first_name"))


def getNumberVoyelle(text:str):
    voyelle = ["a","e","i","o","u","y"]
    occurences = 0
    for i in text:
        if i in voyelle:
            occurences = occurences+1
    return occurences

print(getNumberVoyelle("hello"))

def alternateMaj(text:str):
    text = list(text)
    print(text)
    chaine = ""
    for i in text:
        print(i)
        if i.isupper():
            chaine = chaine+i.lower()
        if i.islower():
            chaine = chaine+i.upper()
    return chaine

print(alternateMaj("BonjOuUuur"))

def removeChar(text:str):
    text = list(text)
    chaine =""
    for i in text:
        if len(chaine)<1 or chaine[len(chaine) - 1] != i:
            chaine = chaine + i
    return chaine


print(removeChar("Bonjouuuur !!! J'ai besoiiiin d'aide...."))

def extraitInitial(text: str):
    text = text.split(" ")
    initial= ""
    for i in text:
        initial =initial+ i[0]
    return initial

print(extraitInitial("Ahmed Bribach Du 22"))


def mask_string(text:str,number):
    return text[:-number]
print(mask_string("gogogogogoogogogo",5))

def is_palindrome(text: str) -> bool:
    text_no_accents = ''.join(
        c for c in unicodedata.normalize('NFD', text)
        if unicodedata.category(c) != 'Mn'
    )
    
    clean_text = re.sub(r'[^a-zA-Z0-0]', '', text_no_accents).lower()
    
    return clean_text == clean_text[::-1]

print(is_palindrome("Eh ! ça va la vache ?"))

def getLongestSequence(chaine: str):
    if not chaine:
        return ""

    actual_subsequence = ""
    last_bigger_subsequence = ""

    for i in chaine:
        # Si la séquence actuelle est vide ou si le caractère est le même que le précédent
        if len(actual_subsequence) == 0 or actual_subsequence[0] == i:
            actual_subsequence += i
        else:
            # On change de caractère : on vérifie si la séquence qui s'achève est la plus longue
            if len(actual_subsequence) > len(last_bigger_subsequence):
                last_bigger_subsequence = actual_subsequence
            # On réinitialise la séquence actuelle avec le nouveau caractère
            actual_subsequence = i

    # Vérification finale après la boucle pour le dernier groupe de caractères
    if len(actual_subsequence) > len(last_bigger_subsequence):
        last_bigger_subsequence = actual_subsequence

    return last_bigger_subsequence

print(getLongestSequence("aaabbccccd"))


def truncate(text: str, max_length: int) -> str:

    if len(text) <= max_length:
        return text
    
    
    return text[:max_length].strip() + "..."

description = "Ceci est une très longue description d'un produit"

print(truncate(description, 20)) 

def capitalize_words(text: str) -> str:
    return text.title()

title = "bienvenue sur notre site web"
print(capitalize_words(title)) 