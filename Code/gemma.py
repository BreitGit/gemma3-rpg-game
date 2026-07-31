import ollama

class Gemma:

    def __init__(self):
        self.model = "gemma3:4b"


    def ask(self, prompt):

        response = ollama.chat(
            model=self.model,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response["message"]["content"]