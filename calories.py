import tkinter as tk
from tkinter import ttk
from tkinter import messagebox


class CalorieTrackerApp:

    RECOMMENDED_MEN = 2500
    RECOMMENDED_WOMEN = 2000
    CALORIES_FOR_ONE_POUND = 500

    def __init__(self, master):
        self.master = master
        master.title("Daily Calorie Tracker & Weight Loss Estimator 🍽️")
        master.geometry("450x350")

        self.gender_var = tk.StringVar(value="Man")
        self.breakfast_cal_var = tk.StringVar(value="")
        self.lunch_cal_var = tk.StringVar(value="")
        self.dinner_cal_var = tk.StringVar(value="")

        self.create_widgets()

    def create_widgets(self):

        main_frame = ttk.Frame(self.master, padding="10 10 10 10")
        main_frame.pack(fill='both', expand=True)

        ttk.Label(main_frame, text="1. Select Your Gender:").grid(row=0, column=0, columnspan=2, sticky='w', pady=5)

        ttk.Radiobutton(main_frame, text="Man", variable=self.gender_var, value="Man").grid(row=1, column=0, sticky='w')
        ttk.Radiobutton(main_frame, text="Woman", variable=self.gender_var, value="Woman").grid(row=1, column=1,
                                                                                                sticky='w')

        ttk.Label(main_frame, text="\n2. Enter Calories Consumed:").grid(row=2, column=0, columnspan=2, sticky='w',
                                                                         pady=5)

        ttk.Label(main_frame, text="Breakfast:").grid(row=3, column=0, sticky='e', padx=5, pady=2)
        ttk.Entry(main_frame, textvariable=self.breakfast_cal_var, width=10).grid(row=3, column=1, sticky='w')

        ttk.Label(main_frame, text="Lunch:").grid(row=4, column=0, sticky='e', padx=5, pady=2)
        ttk.Entry(main_frame, textvariable=self.lunch_cal_var, width=10).grid(row=4, column=1, sticky='w')

        ttk.Label(main_frame, text="Dinner:").grid(row=5, column=0, sticky='e', padx=5, pady=2)
        ttk.Entry(main_frame, textvariable=self.dinner_cal_var, width=10).grid(row=5, column=1, sticky='w')

        ttk.Button(main_frame, text="Calculate Weight Change", command=self.calculate_weight_loss).grid(row=6, column=0,
                                                                                                        columnspan=2,
                                                                                                        pady=20)
        self.result_label = ttk.Label(main_frame, text="Results will appear here.")
        self.result_label.grid(row=7, column=0, columnspan=2, sticky='n')

    def calculate_weight_loss(self):

        try:
            breakfast = int(self.breakfast_cal_var.get() or 0)
            lunch = int(self.lunch_cal_var.get() or 0)
            dinner = int(self.dinner_cal_var.get() or 0)

            if breakfast < 0 or lunch < 0 or dinner < 0:
                raise ValueError("Calories cannot be negative.")

        except ValueError:
            messagebox.showerror("Input Error", "Please enter valid, whole numbers for calories.")
            return

        gender = self.gender_var.get()
        if gender == "Man":
            rdi = self.RECOMMENDED_MEN
        else:  # Woman
            rdi = self.RECOMMENDED_WOMEN

        total_calories = breakfast + lunch + dinner

        calorie_difference = rdi - total_calories

        estimated_weight_change_lbs = calorie_difference / self.CALORIES_FOR_ONE_POUND
        estimated_weight_change_kg = estimated_weight_change_lbs * 0.453592

        self.display_results(rdi, total_calories, calorie_difference, estimated_weight_change_lbs,
                             estimated_weight_change_kg)

    def display_results(self, rdi, total_calories, difference, lbs, kg):



        summary_text = (
            f"Your Recommended Daily Intake (RDI): **{rdi:,} calories**\n"
            f"Total Calories Consumed Today: **{total_calories:,} calories**\n"
        )

        if difference >= 0:
            change_type = "Deficit"
            weight_status = "**You are estimated to lose weight.**"
        else:
            change_type = "Surplus"
            weight_status = "**You are estimated to gain weight.**"

        change_abs_lbs = abs(lbs)
        change_abs_kg = abs(kg)

        result_text = (
            f"\nCalorie {change_type}: {abs(difference):,} calories\n\n"
            f"{weight_status}\n"
            f"Estimated weekly weight change: \n"
            f"  {change_abs_lbs:.2f} lbs ({change_abs_kg:.2f} kg) {'lost' if difference >= 0 else 'gained'}"
        )

        output = (
            f"--- Tracking Summary ---\n"
            f"Gender RDI: {rdi:,} cal\n"
            f"Total Eaten: {total_calories:,} cal\n"
            f"Daily {change_type}: {abs(difference):,} cal\n\n"
            f"--- Weekly Weight Estimate ---\n"
            f"You are estimated to {'lose' if difference >= 0 else 'gain'}:\n"
            f"{change_abs_lbs:.2f} lbs ({change_abs_kg:.2f} kg)"
        )

        self.result_label.config(text=output)


if __name__ == "__main__":
    root = tk.Tk()
    app = CalorieTrackerApp(root)
    root.mainloop()