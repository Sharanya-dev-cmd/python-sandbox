# The Minecraft Christmas Crisis
# Topic of practice: Exceptions
# 24 | December | 2026

village_inventory = {
    "Diamond": 12,
    "Emerald": 20,
    "Gold ingot": 15,
    "Enchanted golden apple": 3,
    "Cookie": 30
}

entities = {
    "Herobrine": "Diamond",
    "Entity 303": "Emerald",
    "Null": "Cookie",
    "Blood Golem": "Enchanted golden apple"
}

who_requests_gift = input("Which entity is requesting a gift? : ").title()

if who_requests_gift in entities:
    print(f"{who_requests_gift} wants some {entities[who_requests_gift].lower()}s!")

    while True:
        try:
            num_gifts_requested = int(input(f"How many {entities[who_requests_gift].lower()}s does {who_requests_gift} want? : "))
            if num_gifts_requested <= 0:
                raise ValueError("Entered request is invalid.") 
        except ValueError:
            print("Entered value is invalid.")
        else:
            if num_gifts_requested <= village_inventory[entities[who_requests_gift]]:
                village_inventory[entities[who_requests_gift]] -= num_gifts_requested
                print(f"Request can be fulfilled. {who_requests_gift} will receive {num_gifts_requested} {entities[who_requests_gift].lower()}s for Christmas!")
                break
            else:
                print(f"There is not enough stock of {entities[who_requests_gift].lower()}s for {who_requests_gift}. The village has only {village_inventory[entities[who_requests_gift]]} {entities[who_requests_gift].lower()}s in stock. Enter another, less greedy amount.")

else:
    print("Entered entity does not exist.")