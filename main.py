import tkinter as tk
from tkinter import messagebox

#the data 

jordan_data = [
    {
        "name": "Petra",
        "category": "Place",
        "desc": "The Rose-Red City carved entirely from rock. One of the Seven Wonders of the World, located in southern Jordan. It was the capital of the Nabataean Kingdom."
    },
    {
        "name": "Wadi Rum",
        "category": "Place",
        "desc": "A vast protected desert wilderness in southern Jordan, known as the Valley of the Moon. It is famous for its red sand dunes and dramatic rock formations."
    },
    {
        "name": "Jerash",
        "category": "Place",
        "desc": "One of the best-preserved Roman cities in the world, located north of Amman. It contains colonnaded streets, temples, and theaters from the ancient Roman era."
    },
    {
        "name": "Dead Sea",
        "category": "Place",
        "desc": "The lowest point on Earth at around 430 meters below sea level. Its extremely salty water lets people float effortlessly on the surface."
    },
    {
        "name": "Aqaba",
        "category": "Place",
        "desc": "Jordan's only coastal city, located on the Red Sea. It is known for its beautiful coral reefs and is a popular destination for diving and snorkeling."
    },
    {
        "name": "Mansaf",
        "category": "Food",
        "desc": "The national dish of Jordan. Lamb slow-cooked in fermented dried yogurt (jameed), served over fragrant rice and topped with nuts. It is eaten at celebrations and gatherings."
    },
    {
        "name": "Knafeh",
        "category": "Food",
        "desc": "A famous Middle Eastern dessert made of shredded wheat pastry layered with soft white cheese, soaked in sweet sugar syrup, and often topped with crushed pistachios."
    },
    {
        "name": "Maqluba",
        "category": "Food",
        "desc": "A traditional one-pot dish whose name means 'upside-down' in Arabic. It is made with rice, vegetables, and meat cooked together, then flipped onto a serving plate."
    },
    {
        "name": "Falafel",
        "category": "Food",
        "desc": "Deep-fried balls made from ground chickpeas or fava beans, mixed with herbs and spices. A popular street food in Jordan, usually served in flatbread with salad and tahini."
    },
    {
        "name": "Hashemite Kingdom Founded",
        "category": "History",
        "desc": "The Hashemite Kingdom of Transjordan was established in 1921 under Emir Abdullah I. It later became the fully independent Kingdom of Jordan in 1946."
    },
    {
        "name": "Battle of Karameh",
        "category": "History",
        "desc": "A famous battle that took place in 1968 near the Jordan River. Jordanian forces and Palestinian fighters successfully resisted a large Israeli military attack, becoming a symbol of Arab resistance."
    },
    {
        "name": "Jordan-Israel Peace Treaty",
        "category": "History",
        "desc": "Signed in 1994, this treaty ended the official state of war between Jordan and Israel. Jordan became only the second Arab country to make peace with Israel after Egypt."
    }
]

favorites_list = [] 

# the functions 

def show_details(event):
    """Display the full details of the selected item from the Listbox into the right frame.""" #for the help()
    selection = my_list.curselection()
    if selection:
        selected_name = my_list.get(selection[0]) #we make selection[0] cuz the curselection() get use a tuple if in the list jerash will be (2,) 
        for item in jordan_data:
            if item["name"] == selected_name:
                lbl_title.config(text=item["name"])
                lbl_category.config(text=f"Category: {item['category']}")
                txt_details.delete("1.0", tk.END)
                txt_details.insert(tk.END, item["desc"])
                break

def search_word(event):
    """Filter the Listbox dynamically to only show items that match the typed search query."""
    typed_text = entry_search.get().lower()
    my_list.delete(0, tk.END) 
    



    
    for item in jordan_data:
        if typed_text in item["name"].lower():
            my_list.insert(tk.END, item["name"])

def add_to_fav():
    """Add the currently selected item to the favorites list and prevent duplicates."""
    current_item = lbl_title.cget("text")
    if current_item == "← Select an item" or current_item == "":
        messagebox.showwarning("Warning", "Please select an item first!")
        return

    if current_item not in favorites_list:
        favorites_list.append(current_item)
        messagebox.showinfo("Success", f"'{current_item}' added to favorites!")
    else:
        messagebox.showinfo("Info", f"'{current_item}' is already in your favorites.")

def show_favorites():
    """Open a Toplevel window to display all items the user has saved to favorites."""
    top = tk.Toplevel(root)
    top.title("My Favorites")
    top.geometry("300x400")
    top.configure(bg="#f0f0f0")

    tk.Label(top, text="⭐ Saved Favorites", font=("Arial", 14, "bold"), bg="#f0f0f0").pack(pady=10)
    
    fav_listbox = tk.Listbox(top, font=("Arial", 12))
    fav_listbox.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

    for fav in favorites_list:
        fav_listbox.insert(tk.END, fav)

def show_about():
    """Open a Toplevel window displaying application, course, and team information."""
    about_win = tk.Toplevel(root)
    about_win.title("About")
    about_win.geometry("400x300")
    about_win.configure(bg="#ffffff")

    tk.Label(about_win, text="Jordanian Heritage Explorer", font=("Arial", 14, "bold"), fg="#0D2B4E", bg="#ffffff").pack(pady=(15, 5))
    tk.Label(about_win, text="Course: Programming Language (2) - 601212", font=("Arial", 11), bg="#ffffff").pack()
    tk.Label(about_win, text="University of Petra - Computer Science", font=("Arial", 11), bg="#ffffff").pack()
    tk.Label(about_win, text="Academic Year: 2025-2026", font=("Arial", 11), bg="#ffffff").pack(pady=(0, 15))

    tk.Label(about_win, text="Team Members:", font=("Arial", 12, "bold"), bg="#ffffff").pack()
    
    tk.Label(about_win, text="1. Ismael Abu Tair - ID: [202411151]", font=("Arial", 11), bg="#ffffff").pack()
    
    
# the gui starts here 
root = tk.Tk()
root.title("Jordanian Heritage Explorer")
root.geometry("820x600")
root.minsize(700, 500) 

menubar = tk.Menu(root)
file_menu = tk.Menu(menubar, tearoff=0)
file_menu.add_command(label="About", command=show_about) 
file_menu.add_separator() #this is line between the about and exit 
file_menu.add_command(label="Exit", command=root.quit)
menubar.add_cascade(label="File", menu=file_menu)
root.config(menu=menubar)

# the left frame for the names of the food, places, history  

frame_left = tk.Frame(root, width=220, bg="#e0e0e0")
frame_left.pack(side=tk.LEFT, fill=tk.Y)

# to show the details of the thing that we selcet in the left frame
frame_right = tk.Frame(root, bg="#ffffff")
frame_right.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

logo_img = tk.PhotoImage(file="python_project_logo-removebg-preview.png").subsample(2, 2) # to set the size of the logo
tk.Label(frame_left, image=logo_img, bg="#e0e0e0").pack(pady=(20, 10))

tk.Label(frame_left, text="Search:", bg="#e0e0e0", font=("Arial", 10, "bold")).pack(anchor=tk.W, padx=10)
entry_search = tk.Entry(frame_left, font=("Arial", 12))
entry_search.pack(fill=tk.X, padx=10, pady=5)
entry_search.bind("<KeyRelease>", search_word) 

my_list = tk.Listbox(frame_left, font=("Arial", 12), selectbackground="#d4af37")
my_list.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

for item in jordan_data:
    my_list.insert(tk.END, item["name"])

my_list.bind("<<ListboxSelect>>", show_details) 

lbl_title = tk.Label(frame_right, text="← Select an item", font=("Arial", 24, "bold"), bg="#ffffff", fg="#0D2B4E")
lbl_title.pack(anchor=tk.W, pady=(20, 5), padx=20)

lbl_category = tk.Label(frame_right, text="", font=("Arial", 14), fg="gray", bg="#ffffff")
lbl_category.pack(anchor=tk.W, pady=5, padx=20)

txt_details = tk.Text(frame_right, font=("Arial", 14), height=8, bg="#f9f9f9", wrap=tk.WORD)
txt_details.pack(fill=tk.BOTH, expand=True, pady=20, padx=20)

frame_buttons = tk.Frame(frame_right, bg="#ffffff")
frame_buttons.pack(fill=tk.X, pady=20, padx=20)

btn_add_fav = tk.Button(frame_buttons, text="⭐ Add to Favorites", font=("Arial", 12, "bold"), bg="#d4af37", fg="white", command=add_to_fav)
btn_add_fav.pack(side=tk.LEFT, padx=(0, 10))

btn_show_fav = tk.Button(frame_buttons, text="📂 View Favorites", font=("Arial", 12), command=show_favorites)
btn_show_fav.pack(side=tk.LEFT)

root.mainloop()


