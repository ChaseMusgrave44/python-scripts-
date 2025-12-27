# File: doctor_view.py (The View/Controller)

from doctor import Doctor


def main():
    """
    Handles the user interaction (View) with the Doctor object (Model).
    """
    # Create the Model instance
    doctor = Doctor()

    # Print the greeting
    print(doctor.getGreeting())

    # Interaction loop
    while True:
        # Get patient input
        sentence = input("\n>> ")

        # Check for signoff/quit condition
        if sentence.upper() == "QUIT":
            # Print the signoff message from the Model
            print(doctor.getSignoff())
            break

        # Get the reply from the Model and print it
        print(doctor.getReply(sentence))


# The entry point for program execution
if __name__ == "__main__":
    main()