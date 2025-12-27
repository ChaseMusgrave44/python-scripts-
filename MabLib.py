def generate_mad_libs():

    print("Welcome to the Mad Libs Generator!")
    print("Please provide the following words:")

    adj1 = input("Enter an adjective: ")
    adj2 = input("Enter another adjective: ")
    adj3 = input("Enter a third adjective: ")
    noun1 = input("Enter a noun (singular): ")
    adj4 = input("Enter a fourth adjective: ")
    place = input("Enter a place (e.g., park, mall): ")
    verb1 = input("Enter a verb (present tense, e.g., 'raining'): ")
    noun2 = input("Enter another noun (singular): ")
    pronoun_possessive = input("Enter a possessive pronoun (e.g., 'his', 'her', 'my'): ")
    noun3 = input("Enter a final noun (singular): ")
    food = input("Enter a type of food (plural): ")

    story = f"""
    *** Your Mad Libs Story ***

    It was a {adj1} and {adj2} evening. We decided to take our {adj3} {noun1}
    for a stroll around the {adj4} {place}. When all of a sudden, it started to {verb1},
    and my {noun2} yelled, "Oh my! {pronoun_possessive} {noun3} is all wet!"
    We all chuckled and scurried back home to eat some {food}.

    ***************************
    """
    print(story)

generate_mad_libs()
