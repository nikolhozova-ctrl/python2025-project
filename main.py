TEXTS = [
    '''Situated about 10 miles west of Kemmerer,
    Fossil Butte is a ruggedly impressive
    topographic feature that rises sharply
    some 1000 feet above Twin Creek Valley
    to an elevation of more than 7500 feet
    above sea level. The butte is located just
    north of US 30 and the Union Pacific Railroad,
    which traverse the valley.''',
    '''At the base of Fossil Butte are the bright
    red, purple, yellow and gray beds of the Wasatch
    Formation. Eroded portions of these horizontal
    beds slope gradually upward from the valley floor
    and steepen abruptly. Overlying them and extending
    to the top of the butte are the much steeper
    buff-to-white beds of the Green River Formation,
    which are about 300 feet thick.''',
    '''The monument contains 8198 acres and protects
    a portion of the largest deposit of freshwater fish
    fossils in the world. The richest fossil fish deposits
    are found in multiple limestone layers, which lie some
    100 feet below the top of the butte. The fossils
    represent several varieties of perch, as well as
    other freshwater genera and herring similar to those
    in modern oceans. Other fish such as paddlefish,
    garpike and stingray are also present.'''
]

users = {
    "bob": "123",     
    "ann": "pass123",  
    "mike": "password123", 
    "liz": "pass123",   
}

username = input("username:")
password = input("password:")


if username in users and users[username] == password:
    print(f"Welcome to the app, {username}")
    print(f"We have {len(TEXTS)} to be analyzed.")

    text_number = input(f"Enter a number between 1 and {len(TEXTS)} to select: ")

    text = TEXTS[int(text_number) - 1]

    print(f"There are {len(text.split())} words in the selected text.")
    print(f"There are {sum(1 for word in text.split() if word.istitle())} titlecase words.")
    print(f"There are {sum(1 for word in text.split() if word.isupper())} uppercase words.")
    print(f"There are {sum(1 for word in text.split() if word.islower())} lowercase words.")
    
    count = 0
    for word in text.split():
        if word.isdigit():
           count += 1   
    print(f"There are {count} numeric strings.")

    total = 0

    for word in text.split():
        if word.isdigit():
            total += int(word)
    print(f"The sum of all the numbers {total}")

    length_count = {}

    for word in text.split():
        word = word.replace(".", "")
        word = word.replace(",", "")
        length = len(word)
        length_count[length] = length_count.get(length, 0) + 1
    print('-' * 40)
    print(f"{'LEN'} | {'OCCURRENCES':<20} | {'NR.':<5}")
    print('-' * 40)

    for length in sorted(length_count):
        print(f"{length:3} | {'*' * length_count[length]:<20} | {length_count[length]:<5}")
    print('-' * 40)

else:
    print("unregistered user, terminating the program..")

