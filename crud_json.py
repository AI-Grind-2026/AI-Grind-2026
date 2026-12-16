import json

def load_data(filename): #also 'filename' is just a placeholder her i could also name it banana right? Aswell as in tyhe others?
    try:
       with open(filename, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        print(f"Not found! Maybe theres no {filename}")
def save_data(filename, data):
    with open(filename, "w")as file:
        json.dump(data, file, indent=4)
garage = load_data("garage.json") #and why do I have to us "" here? Why wont it work without?
for car in garage:
    print(f"{car} has {garage[car]['HP']}hp and costs {garage[car]['Price']}") #what did I do wrong here? Why does it only say the civic line?
while True:
    re_price = input("Which car do you want to re-price? Or (Q)uit ").strip().capitalize()
    if re_price in ("Q", "Quit"): #Why cant I do re-price?
        print("Goodbye!")
        break
    elif re_price in garage:
        print("Perfect!")
        try:
            user_reprice = int(input(f"What new price should the {re_price} get?... "))
            garage[re_price]['Price'] = user_reprice
            save_data('garage.json', garage)
            print("Saved succesfully!")
        except ValueError:
            print("Numbers only. ")
    else:
        print("We dont have that car or you put in numbers like a dumbass...")
    #the price changes but its messy 
    #fixed it, the problem was for car in garage prints out car one by one so it should be in a seperate loop. But instead 
    #dircetly under it sat re_price and input so it ignored the last 2 cars
