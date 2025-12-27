# File: doctor.py

import random


class Doctor:


    HEDGES = ("Please tell me more.",
              "Many of my patients tell me the same thing.",
              "Please continue.")

    QUALIFIERS = ("Why do you say that ",
                  "You seem to think that ",
                  "Can you explain why ")

    REPLACEMENTS = {"I": "you", "me": "you", "my": "your",
                    "we": "you", "us": "you", "mine": "yours"}

    def __init__(self):
        """Initializes the Doctor model."""
        pass

    def getGreeting(self):
        """Returns the initial greeting message."""
        return "Good morning, I hope you are well today.\nWhat can I do for you?"

    def getSignoff(self):
        """Returns the signoff message."""
        return "Have a nice day!"

    def _changePerson(self, sentence):
        """
        Private method to replace first person pronouns with
        second person pronouns in a sentence.
        """
        words = sentence.split()
        replyWords = []
        for word in words:
           
            replyWords.append(self.REPLACEMENTS.get(word, word))
        return " ".join(replyWords)

    def getReply(self, sentence):

        probability = random.randint(1, 4)
        if probability == 1:
            return random.choice(self.HEDGES)
        else:
            return random.choice(self.QUALIFIERS) + self._changePerson(sentence)