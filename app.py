import html
import requests
import random

def get_questions():
    """
    Retrieves trivia questions from the API.
    """
    print("Retriving trivia questions...")
    url = "https://opentdb.com/api.php?amount=5"
    try:
        response = requests.get(
            url, timeout=10
        )
        response.raise_for_status()
        data = response.json()
        results = data["results"]
        print("5 questions successfully retrived!")
    except requests.exceptions.RequestException as error:
        print(f"Request failed: {error}")
    return results

def prepare_answers(data):
    """
    Combines, decodes, and randomizes answers. 
    """
    correct = html.unescape(data["correct_answer"])
    answers = [correct]
    for answer in data["incorrect_answers"]:
        answers.append(html.unescape(answer))

    random.shuffle(answers)

    return answers, correct

def display_questions(data):
    """
    Displays the question and possible answers.
    """
    for question in data:
        ask_question(question)

def get_user_answer():
    """
    Retrieves and validates the player’s selection. 
    """
    pass

def ask_question(data):
    """
    Manages an individual trivia question. 
    """
    both = prepare_answers(data)
    answers = both[0]
    correct = both[1]
    print(f"Category | {html.unescape(data["category"])}")
    print(f"Difficulty | {data["difficulty"]}")
    print(html.unescape(data["question"]))


def display_results():
    """
    Calculates and displays final results. 
    """

def main():
    """
    Controls overall execution. 
    """
    print("========================================")
    print("           TRIVIA CHALLENGE")
    print("========================================")
    data = get_questions()
    display_questions(data)
    


if __name__ == "__main__":
    main()