import random
import json

class Question:
    def __init__(self, a, b, difficulty):
        self.a = a
        self.b = b
        self.answer = a * b
        self.difficulty = difficulty

    def to_dict(self):
        return {
            "a": self.a,
            "b": self.b,
            "answer": self.answer,
            "difficulty": self.difficulty
        }

def generate_question(difficulty):
    """
    Returns a tuple (a, b) representing the multiplication problem a × b.
    The probability of larger numbers increases with difficulty.
    """

    # Number ranges by difficulty
    number_pool = list(range(1, 13))  # 1–12 multiplication tables

    # Probability weights for numbers 1–12
    if difficulty == "easy":
        # Heavy weight on 1–6, lighter on 7–12
        weights = [8, 8, 8, 8, 8, 8, 2, 2, 2, 2, 2, 2]

    elif difficulty == "medium":
        # More balance, but still slightly favor smaller numbers
        weights = [6, 6, 6, 6, 6, 6, 5, 5, 4, 4, 3, 3]

    elif difficulty == "hard":
        # Heavy weight on 7–12
        weights = [2, 2, 2, 2, 3, 3, 8, 8, 8, 8, 8, 8]

    else:
        raise ValueError("Difficulty must be easy, medium, or hard.")

    # Normalize automatically (random.choices handles non-normalized weights)
    a = random.choices(number_pool, weights=weights, k=1)[0]
    b = random.choices(number_pool, weights=weights, k=1)[0]

    return Question(a, b, difficulty)


def generate_json_batch(difficulty, num_questions):
    """Return a JSON-serializable dict with keys:

    - "difficulty": the difficulty string
    - "questions": a list of question dicts (as produced by `Question.to_dict()`)

    This keeps each question as a separate object so duplicate values (e.g. multiple
    questions with the same "a") do not collide.
    """

    q_list = [generate_question(difficulty) for _ in range(num_questions)]
    return {
        "difficulty": difficulty,
        "questions": [q.to_dict() for q in q_list]
    }


def save_json_batch(difficulty, num_questions, filename=None):
    """Generate the batch and write it to a JSON file. Returns the filename."""
    obj = generate_json_batch(difficulty, num_questions)
    if filename is None:
        filename = f"{num_questions}{difficulty}_questions.json"
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
    return filename





# Example usage:
if __name__ == "__main__":
    # Example: print a batch and save it to disk
    print("\n----------------------------------------")
    print("Generating a sample of 5 easy questions")
    print("----------------------------------------")
    batch = generate_json_batch("easy", 5)
    print(json.dumps(batch, indent=2))
    saved = save_json_batch("easy", 5, "sample_questions_easy.json")
    print(f"Saved sample batch to {saved}")
