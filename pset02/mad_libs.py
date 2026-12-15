import random

templates = [
    {
        "text": "The :color :animal jumped over the :adjective :object.",
        "author": "Taylor Jones"
    },
    {
        "text": "Yesterday I saw a :animal eating :food at the :place.",
        "author": "Taylor Jones"
    },
    {
        "text": "My :adjective teacher turned into a :animal during :class.",
        "author": "Taylor Jones"
    },
    {
        "text": (
            "The princess wore a :color dress and married a "
            ":adjective :animal."
        ),
        "author": "Taylor Jones"
    },
    {
        "text": "I went to :place and found a :adjective :object in my bag.",
        "author": "Taylor Jones"
    },
    {
        "text": (
            "My best friend brought a :animal to :place and started "
            ":verb_ending_in_ing."
        ),
        "author": "Taylor Jones"
    },
    {
        "text": "The :adjective superhero saved the city using a :object.",
        "author": "Taylor Jones"
    },
    {
        "text": "For breakfast I ate :number :food and drank :liquid.",
        "author": "Taylor Jones"
    },
    {
        "text": (
            "The :animal became famous after winning a :adjective contest."
        ),
        "author": "Taylor Jones"
    },
    {
        "text": "At midnight, a :color ghost appeared in my :room.",
        "author": "Taylor Jones"
    }
]

yes_answers = {
    "yes", "y", "yeah", "yep", "sure", "si", "sí", "oui", "ok", "okay"
}


def ask_for_word(word_type):
    """Ask for a word between 1 and 30 characters."""
    word_type = word_type.replace("_", " ")
    article = "an" if word_type[0] in "aeiou" else "a"
    while True:
        answer = input(f"Enter {article} {word_type}: ").strip()
        if 1 <= len(answer) <= 30:
            return answer
        print("Please enter 1 to 30 characters.")


def fill_story(text):
    """Fill in the blanks while keeping the story's punctuation."""
    new_words = []
    for word in text.split():
        if word.startswith(":"):
            blank = word.rstrip(".,!?")
            punctuation = word[len(blank):]
            answer = ask_for_word(blank[1:])
            new_words.append(answer + punctuation)
        else:
            new_words.append(word)
    return " ".join(new_words)


def main():
    while True:
        story = random.choice(templates)
        finished_story = fill_story(story["text"])
        print()
        print(finished_story)
        print()
        print("Written by:", story["author"])
        print()
        print()

        again = input("Do you want to play again? ").strip().lower()
        if again not in yes_answers:
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
