from tkinter import *
from PIL import Image, ImageTk
from final_main_game import afnan_main_game

# SETTING UP ROOT WINDOW
root = Tk()
root.title("Fruit-Frenzy")
root.attributes("-fullscreen", True)

# function to exit fullscreen when an event(Escape key) is pressed
def exit_fullscreen(event=None):
    root.attributes("-fullscreen", False)

# bind Escape key to exit_fullscreen function
root.bind("<Escape>", exit_fullscreen)

# ADDING BG IMAGE OR FALLBACK COLOR
def background():
    try:
        image = Image.open("WhatsApp Image 2024-11-10 at 11.44.11 AM.jpeg")
        image = image.resize((root.winfo_screenwidth() ,root.winfo_screenheight()))
        photo = ImageTk.PhotoImage(image)
        image_label = Label(root, image=photo)
        # this bg image is stored in local variable, so if the function ends,
        # it will not display bg image; therefore, we keep a reference to
        # prevent garbage-collection
        image_label.image = photo
        image_label.place(x=0, y=0, relwidth=1, relheight=1)
    except Exception as e:
        print("Background Image is not Found", e)
        # Fallback to a solid color if the image fails to load
        root.config(bg="#202020")

def start_game():
    difficulty = selected_level.get()
    afnan_main_game(difficulty)

selected_level = StringVar(value='EASY')

def difficulty():
    difficulty_window = Toplevel(root)
    difficulty_window.title("Difficulty Level")
    difficulty_window.geometry("600x400+460+260")
    difficulty_window.resizable(False, False)

    Label(difficulty_window, text="SELECT DIFFICULTY", font=("Arial", 16, "bold")).pack(pady=20)

    # radiobuttons for difficulty levels
    levels = ['EASY', 'MEDIUM', 'HARD']
    for level in levels:
        Radiobutton(difficulty_window, text=level, variable=selected_level,
                    value=level, font=("Arial", 14), anchor=W, bg="light pink").pack(anchor=CENTER, pady=10)
    # confirm button to close the difficulty window
    Button(difficulty_window, text="CONFIRM", font=("Arial", 12, 'bold'),
           bg='light green', command=difficulty_window.destroy, padx=10, pady=5).pack(pady=20, anchor=CENTER)




# ADD BUTTONS
def create_buttons():
    # button frame
    button_frame = Frame(root, bg="#202020")
    button_frame.place(relx=0.5, rely=0.6, anchor=CENTER)

    def on_enter(event, button):
        button.config(bg="orange", fg="white")

    def on_leave(event, button):
        button.config(bg="light green", fg="black")

    # buttons
    buttons = [
        {"text" : "PLAY", "command" : start_game},
        {"text" : "DIFFICULTY", "command" : difficulty},
        {"text" : "EXIT", "command" : root.destroy}
    ]

    for idx, button_data in enumerate(buttons):
        button = Button(button_frame, text=button_data["text"], command=button_data["command"], bg='light green',
                        width=12, height=2, font=("Arial", 16, "bold"))
        button.grid(row=0, column=idx, padx=10, pady=5)
        button.bind("<Enter>", lambda event, btn=button: on_enter(event, btn))
        button.bind("<Leave>", lambda event, btn=button: on_leave(event, btn))

def game_name():
    name_frame = Frame(root, bg="#202020")
    name_frame.place(relx=0.5, rely=0.4, anchor=CENTER)
    name = Label(name_frame, text="FRUIT FRENZY", font=("Arial", 64, "bold"), bg="green", fg='white')
    name.pack(padx=10, pady=5, anchor=CENTER)


background()
game_name()
create_buttons()
root.mainloop()
