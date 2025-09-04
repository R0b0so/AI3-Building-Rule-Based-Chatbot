import re, random
# from colorama import Fore, init

destination = {"mountains":["Rocky Mountains", "Himilayas"],
               "cities":["New York", "Tokyo", "Paris"],
               "beaches":["Bali", "Maldives", "Phuket"]}
def packingtips():
    location = input("Where are you traveling").lower()
    days = int(input("How many days are you traveling?"))
    print("I reccomend packing",days/2, "clothes if you are traveling for",days,"days.\n I hope you enjoy your trip at", location)
def reccomend():
    print("Where would you like to travel to? (Beaches, Mountains, Cities)")
    travel = input().lower()
    if travel in destination:
        Suggest = random.choice(destination[travel])
        print(f"How about {Suggest}?")
        like = input("Do you like this destination?").lower()
        if like == "yes":
            print("Enjoy your trip")
        if like == "no":
           reccomend()
def chat():
    name = input("Hello user I am TravelBot what is your name?")
    print("nice to meet you",name,"how may I assist you?")
    while True:
        userinput = input("Packing, Locations, Jokes, Exit.").lower()
        if userinput == "reccomend":
            reccomend()
        elif userinput == "packing":
            packingtips()
        elif userinput == "exit":
            break
        else:
            print("could you rephrase that please?")
chat()