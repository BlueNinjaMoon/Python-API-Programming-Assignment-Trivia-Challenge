import html
import requests

def get_questions():
    """
    Retrieves trivia questions from the API.
    """
    url = "https://opentdb.com/api.php?amount=5"
    try:
        response = requests.get(
            url, timeout=10
        )
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.RequestException as error:
        print(f"Request failed: {error}")
    return data["results"]

def prepare_answers():
    """
    Combines, decodes, and randomizes answers. 
    """
    pass

def display_questions():
    """
    Displays the question and possible answers.
    """
    pass

def get_user_answer():
    """
    Retrieves and validates the player’s selection. 
    """
    pass

def ask_question():
    """
    Manages an individual trivia question. 
    """
    pass

def display_results():
    """
    Calculates and displays final results. 
    """
    pass

def main():
    """
    Controls overall execution. 
    """
    data = get_questions()
    

if __name__ == "__main__":
    main()