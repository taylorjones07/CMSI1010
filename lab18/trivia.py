
import requests
import random
import time
from urllib.parse import unquote

BASE_URL = "https://opentdb.com/api.php"
CATEGORY_URL = "https://opentdb.com/api_category.php"


# Fetch data from an API
def fetch_data(url, params=None):
    response = requests.get(url, params=params, timeout=15)

    if response.status_code != 200:
        raise ValueError(f"API error: {response.status_code}")

    return response.json()


# Get the available trivia categories
def get_categories():
    body = fetch_data(CATEGORY_URL)
    return body["trivia_categories"]


# Allow the user to choose a category
def choose_category():
    categories = get_categories()

    print("\nChoose a category:")
    print("0. Any Category")

    for i, category in enumerate(categories, start=1):
        print(f"{i}. {category['name']}")

    while True:
        choice = input("\nEnter a category number: ").strip()

        if choice.isdigit():
            number = int(choice)

            if number == 0:
                return None

            if 1 <= number <= len(categories):
                return categories[number - 1]["id"]

        print("Please enter a valid category number.")


# Decode the question and answers
def decode_question(question):
    question["category"] = unquote(question["category"])
    question["question"] = unquote(question["question"])
    question["correct_answer"] = unquote(
        question["correct_answer"]
    )
    question["incorrect_answers"] = [
        unquote(answer)
        for answer in question["incorrect_answers"]
    ]

    return question


# Fetch multiple trivia questions
def get_questions(category=None):
    params = {
        "amount": 10,
        "type": "multiple",
        "encode": "url3986"
    }

    if category is not None:
        params["category"] = category

    body = fetch_data(BASE_URL, params)

    if body["response_code"] != 0:
        raise ValueError(
            f"OpenTDB error: {body['response_code']}"
        )

    return [
        decode_question(question)
        for question in body["results"]
    ]


# Display a question and randomize the answers
def ask_question(question):
    print("\n" + "-" * 50)
    print(
        f"Category: {question['category']} | "
        f"Difficulty: {question['difficulty'].title()}"
    )

    print(question["question"])

    correct_answer = question["correct_answer"]

    answers = question["incorrect_answers"] + [
        correct_answer
    ]

    random.shuffle(answers)
    letters = "ABCD"

    for letter, answer in zip(letters, answers):
        print(f"{letter}. {answer}")

    while True:
        guess = input(
            "\nYour answer (A, B, C, D or Q to quit): "
        ).strip().upper()

        if guess in ("Q", "X"):
            return None

        if guess in ("A", "B", "C", "D"):
            break

        print("Please enter A, B, C, D, or Q.")

    selected_answer = answers[letters.index(guess)]

    if selected_answer == correct_answer:
        print("Correct!")
        return True

    print(f"Incorrect! The correct answer was {correct_answer}.")
    return False


# Display the final score
def display_score(correct, incorrect):
    total = correct + incorrect

    print("\n--- Final Score ---")
    print(f"Correct answers: {correct}")
    print(f"Incorrect answers: {incorrect}")
    print(f"Total questions answered: {total}")

    if total > 0:
        percentage = correct / total * 100
        print(f"Accuracy: {percentage:.1f}%")

    print("Thanks for playing!")


# Main trivia game
def play_game():
    print("======================")
    print("     TRIVIA TIME!")
    print("======================")

    correct = 0
    incorrect = 0

    try:
        category = choose_category()

        # Avoid making API requests too quickly
        time.sleep(5)

        while True:
            questions = get_questions(category)
            request_time = time.monotonic()

            for question in questions:
                result = ask_question(question)

                if result is None:
                    display_score(correct, incorrect)
                    return

                if result:
                    correct += 1
                else:
                    incorrect += 1

                print(f"Score: {correct}/{correct + incorrect}")

            # Wait if necessary before requesting more questions
            elapsed = time.monotonic() - request_time
            if elapsed < 5:
                time.sleep(5 - elapsed)

    except (requests.RequestException, ValueError) as error:
        print(f"\nSomething went wrong: {error}")
        display_score(correct, incorrect)


if __name__ == "__main__":
    play_game()
