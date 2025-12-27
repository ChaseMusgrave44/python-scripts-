import random  # <-- Imported the standard random module
import numpy as np


class Student(object):
    """Represents a student."""

    def __init__(self, name, number):
        """All scores are initially 0."""
        self.name = name
        self.scores = []
        for count in range(number):
            self.scores.append(0)

    def getName(self):
        """Returns the student's name."""
        return self.name

    def setScore(self, i, score):
        """Resets the ith score, counting from 1."""
        self.scores[i - 1] = score

    def getScore(self, i):
        """Returns the ith score, counting from 1."""
        return self.scores[i - 1]

    def getAverageScore(self):
        """Returns the average score."""
        if not self.scores:
            return 0.0
        return sum(self.scores) / len(self.scores)

    def getHighScore(self):
        """Returns the highest score."""
        if not self.scores:
            return 0
        return max(self.scores)

    def __str__(self):
        """Returns the string representation of the student."""
        result = "Position Score\n"
        i = 1
        for score in self.scores:
            result += "%4d %3d\n" % (i, score)
            i += 1
        return result

    def randomizeScores(self, size, lower, upper):
        """
        Resets the scores to a list of randomly generated scores
        using random.randint (inclusive of lower and upper).
        """
        # FIX: Using random.randint and list comprehension
        self.scores = [random.randint(lower, upper) for _ in range(size)]

    def __eq__(self, other):
        """Checks if two students are equal based on their names."""
        return self.name == other.name

    def __lt__(self, other):
        """Checks if this student's name is lexicographically less than the other's."""
        return self.name < other.name

    def __ge__(self, other):
        """Checks if this student's name is lexicographically greater than or equal to the other's."""
        return self.name >= other.name

    # --- Statistical Methods using NumPy ---

    def getMean(self):
        """Returns the arithmetic mean (average) of the scores using numpy."""
        if not self.scores:
            return 0.0
        return np.mean(self.scores)

    def getMedian(self):
        """Returns the median of the scores using numpy."""
        if not self.scores:
            return 0.0
        return np.median(self.scores)

    def getMode(self):
        """
        Returns the mode (most frequent score). Manual implementation
        since numpy doesn't provide a mode function.
        """
        if not self.scores:
            return 0.0

        counts = {}
        for score in self.scores:
            counts[score] = counts.get(score, 0) + 1

        max_count = max(counts.values())
        modes = [score for score, count in counts.items() if count == max_count]

        return modes[0] if len(modes) == 1 else modes

    def getStd(self):
        """Returns the population standard deviation of the scores using numpy."""
        if len(self.scores) < 2:
            return 0.0
        # Default ddof=0 for population std dev
        return np.std(self.scores)

        # --- Score Modification Methods ---

    def addScore(self, score):
        """Adds a new score to the end of the list."""
        self.scores.append(score)

    def deleteScore(self, i):
        """Deletes the ith score, counting from 1."""
        if 1 <= i <= len(self.scores):
            # pop uses 0-based index
            return self.scores.pop(i - 1)
        else:
            raise IndexError("Score index out of range")


def main():
    """A simple test."""
    student1 = Student("Ken", 10)
    student1.randomizeScores(10, 75, 100)
    print(student1)
    print(f"Mean: {student1.getMean():.2f}")
    print(f"Median: {student1.getMedian():.2f}")
    print("Mode:", student1.getMode())
    print(f"Standard deviation: {student1.getStd():.2f}")
    print("-" * 20)

    student2 = Student("John", 10)
    student2.randomizeScores(10, 75, 100)

    # Test score modification
    student2.addScore(100)
    student2.deleteScore(1)  # Delete the 1st score

    print(student2)
    print(f"Mean: {student2.getMean():.2f}")
    print(f"Median: {student2.getMedian():.2f}")
    print("Mode:", student2.getMode())
    print(f"Standard deviation: {student2.getStd():.2f}")
    print("-" * 20)

    # Test the comparison methods
    print("Comparing student1 (Ken) and student2 (John):")
    # Comparison is based on name
    print(f"student1 == student2: {student1 == student2}")
    print(f"student1 < student2: {student1 < student2}")
    print(f"student1 >= student2: {student1 >= student2}")


if __name__ == "__main__":
    main()