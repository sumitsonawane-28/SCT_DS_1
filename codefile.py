import pandas as pd
import matplotlib.pyplot as plt
from tkinter import Tk, Label, OptionMenu, StringVar, Frame
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# --- Sample dataset for 2000-2025 ---
# (replace with your real dataset later)
data = {
    "Year": list(range(2000, 2026)),
    "0-29 Years": [500 + i*3 for i in range(26)],   # growing trend
    "30-59 Years": [450 + i*4 for i in range(26)],  # growing trend
    "60+ Years": [100 + i*2 for i in range(26)],    # aging trend
    "Male": [520 + i*4 for i in range(26)],         # male population
    "Female": [530 + i*3 for i in range(26)],       # female population
}
df = pd.DataFrame(data)


# --- Plot Function ---
def plot_population(year):
    year = int(year)
    row = df[df["Year"] == year]
    if row.empty:
        return
    
    # Age group values
    age_groups = ["0-29 Years", "30-59 Years", "60+ Years"]
    population = [row.iloc[0][col] for col in age_groups]

    # Gender values
    male = row.iloc[0]["Male"]
    female = row.iloc[0]["Female"]

    # --- Create subplots ---
    fig, ax = plt.subplots(1, 3, figsize=(15, 5))

    # --- Bar Chart (Age groups) ---
    ax[0].bar(age_groups, population, color=["yellow", "blue", "magenta"])
    ax[0].set_title(f"Population by Age Group ({year})")
    ax[0].set_xlabel("Age Group")
    ax[0].set_ylabel("Population (millions)")

    # --- Histogram (Age distribution synthetic) ---
    age_data = (
        [15] * population[0] +   # 0-29 years
        [45] * population[1] +   # 30-59 years
        [70] * population[2]     # 60+ years
    )
    ax[1].hist(age_data, bins=[0, 30, 60, 90], color="skyblue", edgecolor="black", rwidth=0.85)
    ax[1].set_title(f"Age Distribution Histogram ({year})")
    ax[1].set_xlabel("Age")
    ax[1].set_ylabel("Population Count")

    # --- Gender Histogram ---
    gender_data = (
        ["Male"] * male +
        ["Female"] * female
    )
    ax[2].hist(gender_data, bins=2, color=["green"], edgecolor="black", rwidth=0.85)
    ax[2].set_title(f"Gender Distribution ({year})")
    ax[2].set_xlabel("Gender")
    ax[2].set_ylabel("Population Count")

    # --- Show plots in Tkinter ---
    for widget in frame.winfo_children():
        widget.destroy()
    canvas = FigureCanvasTkAgg(fig, master=frame)
    canvas.draw()
    canvas.get_tk_widget().pack()


# --- Tkinter GUI ---
root = Tk()
root.title("Population Distribution Viewer (2000-2025)")

Label(root, text="Select Year:", font=("Arial", 12)).pack()

selected_year = StringVar()
selected_year.set(df["Year"].iloc[0])  # default year
year_menu = OptionMenu(root, selected_year, *df["Year"], command=plot_population)
year_menu.pack()

frame = Frame(root)
frame.pack()

# Initial plot
plot_population(selected_year.get())

root.mainloop()
