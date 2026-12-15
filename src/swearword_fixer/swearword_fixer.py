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
user_word = ""
def swear_word_fixer(user_word):
    
    if (user_word.replace(" ", "") != 4):
        return user_word 
    else:
        if len(user_word.replace(" ", "")) == 4:
            user_word = user_word.replace("a", "@")
            user_word = user_word.replace("e", "#")
            user_word = user_word.replace("i", "!")
            user_word = user_word.replace("o", "*")
            user_word = user_word.replace("u", "^")
            user_word = user_word.strip() 
            return user_word


if __name__ == "__main__":
    print(swear_word_fixer("idea"))

    """
    Sample tests:
    fixed = swearword_fixer("idea")
    print(fixed)
    """