"""
Fix Four Letter Word
by Kelvin Yang
TODO: READ the README for more specific details
    * Define the following function:
        + swearword_fixer: replace all vowels in a four-letter word with corresponding symbols
        + see the readme for more details
    * Run pytest `pytest`
"""


# Define function
def swearword_fixer(user_word):
      if len(user_word.replace(" ", "")) == 4:
            user_word = user_word.replace("a", "@").replace("A", "@")
            user_word = user_word.replace("e", "#").replace("E", "#")
            user_word = user_word.replace("i", "!").replace("I", "!")
            user_word = user_word.replace("o", "*").replace("O", "*")
            user_word = user_word.replace("u", "^").replace("U", "^")
            user_word = user_word.strip() 
            return user_word.strip()
      elif len(user_word.replace(" ", "")) != 4:
            return user_word.strip()


if __name__ == "__main__":
    print(swearword_fixer(input("Enter a four letter word to censor: ")))
    """
    Sample tests:
    fixed = swearword_fixer("idea")
    print(fixed)
    """