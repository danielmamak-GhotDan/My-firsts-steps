# import random
# names = ["Daniel", "Ania", "Lena", "Filip", "Babcia"]


# while True:
#     print(f"\nMasz do wyboru słowa: ".join(names))
#     search_name = input("\nNapisz jakie słowo wylosuje: ").title()
#     name2= random.choice(names)
#     # name2 = names[index]
#     print(f"\nTwoje wylosowane słowo to: {name2.title()}")
#     if name2.title() == search_name:
#         print("\nZgadłes!!!")
#         break
#     else:
#         print("\nNie zgadłeś")
#         print("\nSpróbuj jeszcze raz")
import time
import random
def time_letter(time_text: str) -> str:
    for time_letter in time_text:
        print(time_letter, end="", flush=True)
        time.sleep(0.05)














users= ["Rower", "Piłka", "TV", "PS5"]
numbers_list = [10, 50, 100, 250]
names = ["Roman", "Bogdan", "Kazik", "Zenek"]
points_filip = 0
points_lena = 0
points_ania = 0
points_daniel = 0
time_letter("\t\tRUNDA 1 !!!")
while True:
    time_letter(f"\n\nMasz do wyboru słowa: {users}")
    time.sleep(1)
   
    name_filip = input("\n\t\tFilip!!!\nPodaj słowo, które zostanie wylosowane: ")
    time.sleep(1)
    name_lena = input("\n\t\tLena!!!\nTeraz Twoja kolej: ")
    time.sleep(1)
    name_ania = input("\n\tAniu Kochanie!!!\nTwoj strzał: ")
    time.sleep(1)
    name_daniel = input("\n\t\tDaniel!!!\njak Ty myslisz: ")


    user = random.choice(users)
    time.sleep(2)
    time_letter(f"\n\tWylosowane słowo to: ")
    time.sleep(2)
    time_letter(f"\n\t\t{user}")
    time.sleep(2)
    if user == name_filip:
        points_filip += 1
        time.sleep(1)
        time_letter("\n\t\tZgadł Filip")
        time.sleep(1)
        time_letter("\t\tZdobyłeś punkt")
        text_filip = ["\tSIGMA!!!", "\tŁoł, dobry jesteś jak mówią"]
        random_text_filip = random.choice(text_filip)
        time.sleep(2)
        time_letter(f"{random_text_filip}")
       
    elif user == name_lena:
        points_lena += 1
        time.sleep(1)
        time_letter("\n\t\tZgadła Lena")
        time.sleep(1)
        time_letter("\t\tZdobyłaś punkt")
        text_lena = ["\tNiesamowita zdolność, czytać w myślach komputera", "\tLena, jestes SIGMA!!!"]
        random_text_lena = random.choice(text_lena)
        time.sleep(2)
        time_letter(f"{random_text_lena}")
       
    elif user == name_ania:
        points_ania += 1
        time.sleep(1)
        time_letter("\n\t\tZgadła Ania")
        time.sleep(1)
        time_letter("\t\tZdobyłaś punkt")
        text_ania = ["\tAnia mam nadzieje, że nie czytasz w myślach mężowi", "\tAnia!!! Jesteś niesamowita"]
        random_text_ania = random.choice(text_ania)
        time.sleep(2)
        time_letter(f"{random_text_ania}")
       
    elif user == name_daniel:
        points_daniel += 1
        time.sleep(1)
        time_letter("\n\t\tZgadł Daniel")
        time.sleep(1)
        time_letter("\t\tZdobyłeś punkt")
        text_daniel = ["\tMasz moc, uważajcie na niego", "\tDaniel, właśnie zdradziłeś swoją zdolność"]
        random_text_daniel = random.choice(text_daniel)
        time.sleep(2)
        time_letter(f"{random_text_daniel}")
    else:
        box =("\n\tNikt nie zgadł", "\nBrak punktów Kochani...weźcie się w garść")
        los_box = random.choice(box)
        time_letter(f"{los_box}")
    time.sleep(2)    
    print(
        f"""\n\tPunkty Leny: {points_lena}
        Pynkty Filipa: {points_filip}
        Punkty Ani: {points_ania}
        Punkty Daniela: {points_daniel}"""
    )
    # break
   
    print("\t\tRUNDA 2 !!!")


   
    print(f"\n\nMasz do wyboru liczby: {numbers_list}")
    number_filip = int(input("\n\t\tFilip!!!\nPodaj liczbę, która zostanie wylosowana: "))
    number_lena = int(input("\n\t\tLena!!!\nTeraz Twoja kolej: "))
    number_ania = int(input("\n\tAniu Kochanie!!!\nTwoj strzał: "))
    number_daniel = int(input("\n\t\tDaniel!!!\njak Ty myslisz: "))
    number2 = int(random.choice(numbers_list))
    time.sleep(2)
    print(f"\n\tWylosowana liczba to: ")
    time.sleep(2)
    print(f"\n\t\t{number2}")
    time.sleep(1)
    if number2 == number_filip:
        points_filip += 1
        print("\n\t\tZgadł Filip")
        print("\t\tZdobyłeś punkt")
        text_filip = ["\tSIGMA!!!", "\tŁoł, dobry jesteś jak mówią"]
        random_text_filip = random.choice(text_filip)
        print(f"{random_text_filip}")
       
    elif number2 == number_lena:
        points_lena += 1
        print("\n\t\tZgadła Lena")
        print("\t\tZdobyłaś punkt")
        text_lena = ["\tNiesamowita zdolność, czytać w myślach komputera", "\tLena, jestes SIGMA!!!"]
        random_text_lena = random.choice(text_lena)
        print(f"{random_text_lena}")
       
    elif number2 == number_ania:
        points_ania += 1
        print("\n\t\tZgadła Ania")
        print("\t\tZdobyłaś punkt")
        text_ania = ["\tAnia mam nadzieje, że nie czytasz w myślach mężowi", "\tAnia!!! Jesteś niesamowita"]
        random_text_ania = random.choice(text_ania)
        print(f"{random_text_ania}")
       
    elif number2 == number_daniel:
        points_daniel += 1
        print("\n\t\tZgadł Daniel")
        print("\t\tZdobyłeś punkt")
        text_daniel = ["\tMasz moc, uważajcie na niego", "\tDaniel, właśnie zdradziłeś swoją zdolność"]
        random_text_daniel = random.choice(text_daniel)
        print(f"{random_text_daniel}")
    else:
        box =("\n\tNikt nie zgadł", "\nBrak punktów Kochani...weźcie się w garść")
        los_box = random.choice(box)
        print(f"{los_box}")
       
    print(
        f"""\n\tPunkty Leny: {points_lena}
        Pynkty Filipa: {points_filip}
        Punkty Ani: {points_ania}
        Punkty Daniela: {points_daniel}"""
    )
   


    print("\n\tRUNDA 3")
    print("\n\tGOTOWI?")


   
    print(f"\n\nW tej rundzie masz do wyboru imiona: {names}")
    names_filip = (input("\n\t\tFilip!!!\nPodaj tym razem imię, które zostanie wylosowana: "))
    names_lena = (input("\n\t\tLena!!!\nTwoja kolej: "))
    names_ania = (input("\n\tAniu Kochanie!!!\nStrzelaj: "))
    names_daniel = (input("\n\t\tDaniel!!!\nTy na pewno wiesz: "))
    name = random.choice(names)
    time.sleep(2)
    print(f"\n\tWylosowana liczba to: {name}")
    time.sleep(2)
    if name == names_filip:
        points_filip += 1
        print("\n\t\tZgadł Filip")
        print("\t\tZdobyłeś punkt")
        text_filip = ["\tSIGMA!!!", "\tŁoł, dobry jesteś jak mówią"]
        random_text_filip = random.choice(text_filip)
        print(f"{random_text_filip}")
       
    elif name == names_lena:
        points_lena += 1
        print("\n\t\tZgadła Lena")
        print("\t\tZdobyłaś punkt")
        text_lena = ["\tNiesamowita zdolność, czytać w myślach komputera", "\tLena, jestes SIGMA!!!"]
        random_text_lena = random.choice(text_lena)
        print(f"{random_text_lena}")
       
    elif name == names_ania:
        points_ania += 1
        print("\n\t\tZgadła Ania")
        print("\t\tZdobyłaś punkt")
        text_ania = ["\tAnia mam nadzieje, że nie czytasz w myślach mężowi", "\tAnia!!! Jesteś niesamowita"]
        random_text_ania = random.choice(text_ania)
        print(f"{random_text_ania}")
       
    elif name == names_daniel:
        points_daniel += 1
        print("\n\t\tZgadł Daniel")
        print("\t\tZdobyłeś punkt")
        text_daniel = ["\tMasz moc, uważajcie na niego", "\tDaniel, właśnie zdradziłeś swoją zdolność"]
        random_text_daniel = random.choice(text_daniel)
        print(f"{random_text_daniel}")
    else:
        box =("\n\tNikt nie zgadł", "\nBrak punktów Kochani...weźcie się w garść")
        los_box = random.choice(box)
        print(f"{los_box}")
       
    print(
        f"""\n\tPunkty Leny: {points_lena}
        Pynkty Filipa: {points_filip}
        Punkty Ani: {points_ania}
        Punkty Daniela: {points_daniel}"""
    )
   
       
     









