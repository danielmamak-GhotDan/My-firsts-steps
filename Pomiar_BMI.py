import os
prompt = "Podaj swoją wagę w kg: "
prompt2 = "Podaj swój wzrost w cm: "
prompt3 = "Podaj swoją płeć: K/M: "
prompt4 = "Podaj wiek: "
while True: 
    wiek_str = input(prompt4)
    os.system("cls")
    wiek = float(wiek_str)
    if wiek <=0: 
        print("Podaj prawidłową wartość")
    elif wiek > 120: 
        print("Za duzą wartość")
    else:
        break

while True:
    plec_str = input(prompt3)
    os.system("cls")
    if plec_str.upper() != "K" and plec_str.upper() != "M": 
        print("Podaj zalecaną wartość")
    else: 
        break
    
while True: 
    waga_str = input(prompt)
    os.system("cls")
    waga = float(waga_str)
    try:
        if waga <= 0: 
            print("Wartość musi być większa od 0")
        elif waga > 200: 
            print("Wartość jest za duża")
        else: 
            break
        print("Podaj wiek od 1 do 120")
    except ValueError:
        print("Podaj wartość jako liczbę")

while True: 
    wzrost_str = input(prompt2)
    os.system("cls")
    wzrost = float(wzrost_str)
    if wzrost <= 0: 
        print("Wartość musi być większa od 0")
    elif wzrost > 250: 
        print("Wartość jest za duża")
    else: 
        break
wzrost_m = wzrost / 100
BMI =  waga / wzrost_m ** 2
print("\tWSKAŹNIK MASY CIAŁA")
print("------------------------------")
print(f"BMI: {BMI:.3f}", end="\n")
print("------------------------------")
if plec_str.upper() == "M": 
    print("Płeć: Meżczyzna", end="\n")
else: 
    print("Płeć: Kobieta", end="\n")
print("------------------------------")
print(f"Wiek: {int(wiek)} lat", end="\n")
print("------------------------------")
print(f"Wzrost: {int(wzrost)} cm", end="\n")
print("------------------------------")
if wiek <= 19: 
    if BMI < 5: 
       print("\tNiedowaga")
    elif 85 < BMI < 94: 
       print("\tNadwaga")
    elif BMI > 95: 
        print("\tOtyłość")
    else: 
       print("\tWaga prawidłowa")
else: 
    if BMI < 18.5: 
       print("\tNiedowaga")
    elif 25 < BMI < 29.9: 
       print("\tNadwaga")
    elif BMI > 30: 
        print("\tOtyłość")
    else: 
       print("\tWaga prawidłowa")
