# from tkinter import *
# from tkinter import messagebox
# from PyMultiDictionary import MultiDictionary
# from tkinter import scrolledtext


# dictionary = MultiDictionary()

# def search_word():
#     word = entry.get().strip()
#     if not word:
#         messagebox.showwarning("Input Error","Please enter a word.")
#         return
    
#     output.delete(1.0,END)
#     output.insert(END,f"🔍 Word: {word}\n\n")

#     try :
#         meaning = dictionary.meaning("en", word)
#         output.insert(END,"📘 Meaning:\n")
#         for m in meaning:
#             output.insert(END,f" - {m}\n")

#         synonyms = dictionary.synonym("en", word)
#         output.insert(END, "\n🔁 Synonyms:\n")
#         for s in synonyms:
#             output.insert(END, f" - {s}\n")

#         antonyms = dictionary.antonyms("en",word)
#         output.insert(END,"\n🚫 Antonyms:\n")
#         for a in antonyms:
#             output.insert(END,f" - {a}\n")
#     except Exception as e:
#         output.insert(END,f"⚠️ Error: Could not fetch data.\n{e}")

# root = Tk()
# root.title("dictionary App")
# root.geometry("1270x720")

# Label(root, text="Enter a word:", font = ("Arial", 12)).pack(pady=10)
# entry = Entry(root, font=("Arial", 12)).pack(pady=10)


# Button(root, text="Search", command=search_word, font=("Arial", 12)).pack(pady=10)

# output = Text(root, wrap=WORD, font=("Arial", 12))
# output.pack(expand=True, fill='both', padx=10, pady=10)

# root.mainloop()


from tkinter import *
from tkinter import messagebox
from PyMultiDictionary import MultiDictionary

# Initialize dictionary object
dictionary = MultiDictionary()

# Function to fetch and display results
def search_word():
    word = entry.get().strip()
    if not word:
        messagebox.showwarning("Input Error", "Please enter a word.")
        return

    output.delete(1.0, END)
    output.insert(END, f"🔍 Word: {word}\n\n")

    try:
        # Meaning
        meaning = dictionary.meaning('en', word)
        output.insert(END, "📘 Meaning:\n")
        for m in meaning:
            output.insert(END, f" - {m}\n")

        # Synonyms
        synonyms = dictionary.synonym('en', word)
        output.insert(END, "\n🔁 Synonyms:\n")
        for s in synonyms:
            output.insert(END, f" - {s}\n")

        # Antonyms
        antonyms = dictionary.antonym('en', word)
        output.insert(END, "\n🚫 Antonyms:\n")
        for a in antonyms:
            output.insert(END, f" - {a}\n")

    except Exception as e:
        output.insert(END, f"⚠️ Error: Could not fetch data.\n{e}")

# GUI setup
root = Tk()
root.title("Dictionary App")
root.geometry("500x400")

Label(root, text="Enter a word:", font=("Arial", 12)).pack(pady=10)
entry = Entry(root, font=("Arial", 14), width=30)
entry.pack()

Button(root, text="Search", command=search_word, font=("Arial", 12)).pack(pady=10)

output = Text(root, wrap=WORD, font=("Arial", 12))
output.pack(expand=True, fill='both', padx=10, pady=10)

root.mainloop()