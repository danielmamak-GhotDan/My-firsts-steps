import random

words = {
   "fix": "naprawić",
   "raise": "zgłosić",
   "write": "zapisać",
   "fetch": "pobrać",
   "parse": "analizować",
   "read": "odczytać",
   "send": "wyślij", 
   "receive": "odbierz",
   "safe": "miejsce",
   "wallet": "portfel",
   "have": "mam", 
   "shortcut": "skrót", 
   "been": "został", 
   "coverage": "zasięg", 
   "polling": "głosować",
}

eng_words = list(words.keys())
random.shuffle(eng_words)
count_plus = 0
count_minus = 0

while True:
    for i in eng_words: 
        pl = words[i]
        word = input(f"Co to znaczy {i}?: ")
        if word == pl: 
            count_plus += 1
            print("BRAWO!!!")
        else:
            count_minus += 1
            print("ŹLE!!!")
            print(f"Prawidłowe to {pl}")
    break
print(f"Zrobiłeś dobrze: {count_plus}")
print(f"Zrobiłeś źle: {count_minus}")