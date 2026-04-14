from pyswip import Prolog

# -------------------------------
# Initialize Prolog
# -------------------------------
prolog = Prolog()
prolog.consult("familytree.pl")


# -------------------------------
# Parse Question (English + Sesotho)
# -------------------------------
def parse_question(question):
    """
    Supports:
    ENGLISH:
        Who is the father of jess?
        Who is jess's father?
        Who are the siblings of jess?

    SESOTHO:
        Ntate oa jess ke mang?
        Mme oa jess ke mang?
        Abuti oa simon ke mang?
        Ausi oa jess ke mang?
    """

    question = question.lower().strip().replace("?", "")
    words = question.split()

    if len(words) < 3:
        return None, None, None, None

    # English relationship mapping
    english_map = {
        "father": "father_of",
        "mother": "mother_of",
        "grandfather": "grandfather_of",
        "grandmother": "grandmother_of",
        "sister": "sister_of",
        "brother": "brother_of",
        "aunt": "aunt_of",
        "uncle": "uncle_of",
        "ancestor": "ancestor_of",
        "siblings": ["sister_of", "brother_of"],
        "brothers": "brother_of",
        "sisters": "sister_of",
        "ancestors": "ancestor_of"
    }

    # Sesotho relationship mapping
    sesotho_map = {
        "ntate": "father_of",
        "mme": "mother_of",
        "abuti": "brother_of",
        "ausi": "sister_of",
        "malome": "uncle_of",
        "rakhali": "aunt_of"
    }

    # -------------------------------
    # ENGLISH FORMAT 1
    # Who is the father of jess
    # -------------------------------
    if words[0] == "who" and "of" in words:
        relationship = words[3]
        person = words[-1]

        if relationship in english_map:
            return english_map[relationship], relationship, person, "english"

    # -------------------------------
    # ENGLISH FORMAT 2
    # Who is jess's father
    # -------------------------------
    if words[0] == "who" and "'s" in question:
        person = words[2].replace("'s", "")
        relationship = words[3]

        if relationship in english_map:
            return english_map[relationship], relationship, person, "english"

    # -------------------------------
    # SESOTHO FORMAT
    # Ntate oa jess ke mang
    # -------------------------------
    if words[0] in sesotho_map and "oa" in words:
        relationship = words[0]
        person = words[2]

        return sesotho_map[relationship], relationship, person, "sesotho"

    return None, None, None, None


# -------------------------------
# Check if person exists
# -------------------------------
def person_exists(name):
    male_query = list(prolog.query(f"male({name})"))
    female_query = list(prolog.query(f"female({name})"))
    return bool(male_query or female_query)


# -------------------------------
# Generate Response
# -------------------------------
def generate_response(results, relationship, person, language):

    if not results:
        if language == "sesotho":
            return f"Ha ho {relationship} oa fumanehang bakeng sa {person.capitalize()}."
        else:
            return f"No {relationship} found for {person.capitalize()}."

    names = list(set([result["X"].capitalize() for result in results]))

    # -------------------------------
    # SESOTHO RESPONSE
    # -------------------------------
    if language == "sesotho":
        if len(names) == 1:
            return f"{names[0]} ke {relationship} oa {person.capitalize()}."
        else:
            names_str = ", ".join(names[:-1]) + " le " + names[-1]
            return f"{names_str} ke {relationship} ba {person.capitalize()}."

    # -------------------------------
    # ENGLISH RESPONSE
    # -------------------------------
    else:
        if len(names) == 1:
            return f"{names[0]} is {person.capitalize()}'s {relationship.rstrip('s')}."
        else:
            names_str = ", ".join(names[:-1]) + " and " + names[-1]
            return f"{names_str} are {person.capitalize()}'s {relationship}."


# -------------------------------
# Main System Loop
# -------------------------------
def main():
    print("===================================")
    print("     Kinship (Likamano) System")
    print(" Type 'exit' to quit the program")
    print("===================================\n")

    while True:
        user_input = input("Ask a question: ")

        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        predicate, relationship, person, language = parse_question(user_input)

        if not predicate:
            print("Sorry, I did not understand the question.")
            continue

        if not person_exists(person):
            if language == "sesotho":
                print(f"{person.capitalize()} ha a fumanehe lenaneng la lelapa.")
            else:
                print(f"{person.capitalize()} does not exist in the family tree.")
            continue

        all_results = []

        if isinstance(predicate, list):
            for pred in predicate:
                query = f"{pred}(X, {person})"
                results = list(prolog.query(query))
                all_results.extend(results)
        else:
            query = f"{predicate}(X, {person})"
            all_results = list(prolog.query(query))

        response = generate_response(all_results, relationship, person, language)
        print(response)


if __name__ == "__main__":
    main()