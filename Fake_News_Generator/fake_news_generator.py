# import random module
import random
# make a dictionary of category of fake news 
category = {
"general": 
{
"persons" : ["Sharukh Khan", "Timothy Chalamate", "Salman Khan", "Prime minister Modi", "Virat Kohli", "Putin"],
"actions" : ["eat golgappa", "clean dishes", "dances on UP song", "rant about samosa", "is singing", "driving a nano", "steal icecream from a kid"],
"places" : ["at Chandni chowk", "in Agra", "in China", "at india gate", "near Papaya petrolpump", "in a metro", "near Ganga ghat"]
},
"sports" :
{
"persons": ["MS Dhoni", "Messi", "Neeraj Chopra"],
        "actions": ["bowls with a football", "wins a sleeping medal", "dribbles a watermelon"],
        "places": ["at Wankhede Stadium", "at the FIFA final", "on a tennis court"]
}}
print("----BREAKING NEWS----")

# define function for generating headline if category available in existing categories
def generate_headline(category_name):
    data = category.get(category_name)
    if data:
        person = random.choice(data["persons"])
        action = random.choice(data["actions"])
        place = random.choice(data["places"])
        return f"{person} {action} {place}"
    else:
        return f"Category Not Found!"

# define function for custom headline
def custom_headline(p,a,pl):
    return f"{p} {a} {pl}"

# define function to save headlines
def save_headline():
    with open("fake_headline.txt", "a") as f:
        f.write(f"{result} \n")
        return f" Your headlines saved successfully!"

# start the loop
while True:
    print(f"Available categories {', '.join(category.keys())}")
    print(f"If you want custom headlines enter 'custom'")
    choice = input("Enter category of your news: ").strip().lower() 
    # when choice is custom
    if choice=="custom":
        user_p = input("Enter name of the person: ")
        user_a = input("Enter action: ")
        user_pl = input("Enter the place: ")
        result = custom_headline(user_p, user_a, user_pl)
        print(result)
    # if choice not custom    
    else:
        result = generate_headline(choice)
        print(result)
    # ask user for more headline 
    user_input = input("Do you want one more fake news?(y/n)")
    if user_input.strip().lower() == "n":
        # if no more headline then ask to save headlines
        save_input = input("Do you want to save the headlines?(y/n)").strip().lower()
        if save_input == "y":
            save_headline()
            break
        else:
            break
print("Thanks for using us. Have a good day!")

 
