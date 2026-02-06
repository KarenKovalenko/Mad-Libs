import random
import textwrap

FINAL_TITLE = 'Here is the story that you created!'

def main():

    while True:
        try:
            user_pick = int(input(
                "Which story do you want? Enter the number 1-3, or '4' for random story.Enter 5 for exit.\n"
                "1.Hospital\n2.Camping\n3.Castle\n4.Random story\n5.Exit:\n> "))
            if user_pick not in range(1, 6):
                raise ValueError
            break
        except ValueError:
            print("Error! Please enter a number from 1 to 5.")

    if user_pick == 1:
        print_hospital_story()
    elif user_pick == 2:
        print_camping_story()
    elif user_pick == 3:
        print_castle_story()
    elif user_pick == 4:
        random_story()
    else:
        print("Goodbye! Thanks for playing!")
        return


def get_string(prompt):
    while True:
        value = input(prompt).strip()

        if not value:
            print("There should be a string here.")
        elif " " in value:
            print("Please enter only ONE word (no spaces).")
        elif not value.isalpha():
            print("Only letters are allowed. No numbers or symbols.")
        else:
            return value


def get_ing_string(prompt):
    while True:
        value = input(prompt).strip().lower()

        if not value:
            print("There should be a string here.")
        elif " " in value:
            print("Please enter only ONE word (no spaces).")
        elif not value.isalpha():
            print("Only letters are allowed.")
        elif not value.endswith("ing"):
            print("The word must end with 'ing'.")
        else:
            return value


def get_ly_string(prompt):
    while True:
        value = input(prompt).strip().lower()

        if not value:
            print("There should be a string here.")
        elif " " in value:
            print("Please enter only ONE word (no spaces).")
        elif not value.isalpha():
            print("Only letters are allowed.")
        elif not value.endswith("ly"):
            print("The word must end with 'ly'.")
        else:
            return value


def get_positive_int(prompt):
    while True:
        user_input = input(prompt)

        if " " in user_input:
            print("Spaces are not allowed. Enter one number.")
            continue

        try:
            value = int(user_input)
            if value <= 0:
                raise ValueError
            return value
        except ValueError:
            print("Please enter a positive integer. Text, symbols, empty values, zero, and negative values are not allowed!")


def print_hospital_story():

    number = get_positive_int('Input a number: ')
    measure_of_time = get_string('Input measure of time: ')
    mode_of_transportation = get_string('Input mode of transportation: ')
    adjective = get_string('Input adjective: ')
    adjective2 = get_string('Input another adjective: ')
    noun = get_string('Input a noun: ')
    color = get_string('Input a color: ')
    part_of_the_body = get_string('Input part of the body: ')
    verb = get_string('Input a verb: ')
    number2 = get_positive_int('Input a number: ')
    noun2 = get_string('Input a noun: ')
    noun3 = get_string('Input a noun: ')
    part_of_the_body2 = get_string('Input part of the body: ')
    verb2 = get_string('Input a verb: ')
    noun4 = get_string('Input a noun: ')
    adjective3 = get_string('Input another adjective: ')
    silly_word = get_string('Input a silly word: ')
    noun5 = get_string('Input a noun: ')

    text = (f"""It was about {number} {measure_of_time} ago when I arrived at the hospital 
in a {mode_of_transportation}. The hospital is a/an {adjective} place, 
there are a lot of {adjective2} {noun} here. There are nurses here who have 
{color} {part_of_the_body}. If someone wants to come into my room 
I told them that they have to {verb} first. I have decorated my room with {number2} 
{noun2}. Today I talked to a doctor and they were wearing a {noun3} on their
{part_of_the_body2}. I heard that all doctors {verb2} {noun4} every day for breakfast. 
The most {adjective3} thing about being in the hospital is the {silly_word} {noun5}!
""")
    formatted = textwrap.fill(text, width=50)
    print(FINAL_TITLE)
    print('------------------------------------')
    print(formatted)

def print_camping_story():
    person_name = get_string('Input a proper noun (Person Name): ')
    noun = get_string('Input a noun: ')
    adjective = get_string('Input adjective (Feeling): ')
    verb = get_string('Input a verb: ')
    adjective2 = get_string('Input another adjective (Feeling) : ')
    animal = get_string('Input an animal: ')
    verb2 = get_string('Input a verb: ')
    color = get_string('Input a color: ')
    verb3 = get_ing_string('Input a verb (ending in ing): ')
    adverb = get_ly_string('Input adverb (ending in ly): ')
    number = get_positive_int('Input a number: ')
    measure_of_time = get_string('Input measure of time: ')
    color2 = get_string('Input a color: ')
    animal2 = get_string('Input an animal: ')
    number2 = get_positive_int('Input a number: ')
    silly_word = get_string('Input a silly word: ')
    noun2 = get_string('Input a noun: ')

    text = (f"""This weekend I am going camping with {person_name}. 
I packed my lantern, sleeping bag, and {noun}. I am so {adjective} to {verb} in a tent. 
I am {adjective2} we might see a(n) {animal}, I hear they’re kind of dangerous. 
While we’re camping, we are going to hike, fish, and {verb2}. I have heard that the {color} 
lake is great for {verb3}. Then we will {adverb} hike through 
the forest for {number} {measure_of_time}. If I see a {color2} {animal2} while hiking, I am going 
to bring it home as a pet! At night we will tell {number2} {silly_word} stories and roast 
{noun2} around the campfire!!""")
    formatted = textwrap.fill(text, width=50)
    print(FINAL_TITLE)
    print('------------------------------------')
    print(formatted)


def print_castle_story():
    person_name = get_string('Input a proper noun (Person Name): ')
    adjective = get_string('Input adjective: ')
    color = get_string('Input a color: ')
    animal = get_string('Input an animal: ')
    place = get_string('Input the place: ')
    adjective2 = get_string('Input another adjective: ')
    magical_creature = get_string('Input the magical creature (Plural): ')
    adjective3 = get_string('Input another adjective: ')
    magical_creature2 = get_string('Input the magical creature (Plural): ')
    room = get_string('Input the room in a house: ')
    noun = get_string('Input a noun: ')
    noun2 = get_string('Input a noun: ')
    noun3 = get_string('Input a noun(Plural): ')
    adjective4 = get_string('Input adjective: ')
    noun4 = get_string('Input a noun(Plural): ')
    number = get_positive_int('Input a number: ')
    measure_of_time = get_string('Input measure of time: ')
    verb = get_ing_string('Input a verb (ending in ing): ')
    adjective5 = get_string('Input adjective: ')
    noun5 = get_string('Input a noun: ')

    text = (f"""Dear {person_name}, I am writing to you from a {adjective} 
castle in an enchanted forest. I found myself here one day after going for a ride 
on a {color} {animal} in {place}. There are {adjective2} {magical_creature}
and {adjective3} {magical_creature2} here! In the {room} there is 
a pool full of {noun}. I fall asleep each night on a {noun2} of {noun3} and 
dream of {adjective4} {noun4}. It feels as though I have lived here for 
{number} {measure_of_time}. I hope one day you can visit, although the only way to get
here now is {verb} on a {adjective5} {noun5}!!""")
    formatted = textwrap.fill(text, width=50)
    print(FINAL_TITLE)
    print('------------------------------------')
    print(formatted)

def random_story():

    story = random.randint(1, 3)
    if story == 1:
        print_hospital_story()
    elif story == 2:
        print_camping_story()
    else:
        print_castle_story()


main()
