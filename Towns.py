def update_towns_file(filename="Towns.txt"):

    towns_to_add = ["Mustang", "Buffalo", "Lawton", "Miami"]

    updated_lines = []

    try:
        with open(filename, "r") as f:
            for line in f:

                town = line.strip()

                if town == "Picher":
                    continue
                elif town == "Deer Creek":
                    updated_lines.append("Guthrie")
                else:
                    updated_lines.append(town)

        updated_lines.extend(towns_to_add)

        with open(filename, "w") as f:
            for town in updated_lines:
                f.write(f"{town}\n")

        print(f"File '{filename}' updated successfully.")

    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    update_towns_file()
