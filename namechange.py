import tkinter as tk

# Function to change the college name
def change_name():
    """
    Replaces 'Rose' with 'Sciss', then adds 'ortail' to the rest of the string,
    and updates the label in the GUI.
    """
    original_name = "Rose State College"
    # Find the index of "Rose" to handle potential variations, though here it's fixed
    try:
        rose_index = original_name.index("Rose")
        # Extract "Rose" part and the " State College" part
        after_rose_part = original_name[rose_index + len("Rose"):]
        # Replace "Rose" with "Sciss" and concatenate with "ortail" and the rest
        new_name = "Sciss" + "ortail" + after_rose_part
        name_label.config(text=new_name) # Update the label text
        change_button.config(state=tk.DISABLED) # Optionally disable the button after one click
    except ValueError:
        name_label.config(text="Error: 'Rose' not found in the original name.")

# Create the main window
window = tk.Tk()
window.title("College Name Changer")
window.geometry("400x150") # Set a reasonable window size

# Label to display the original name initially
original_name_text = "Original Name: Rose State College"
name_label = tk.Label(window, text=original_name_text, font=("Helvetica", 16))
name_label.pack(pady=20) # Add padding for better layout

# Button to trigger the name change
change_button = tk.Button(window, text="Change Name to Scissortail State College", command=change_name)
change_button.pack(pady=10)

# Start the Tkinter event loop
window.mainloop()
