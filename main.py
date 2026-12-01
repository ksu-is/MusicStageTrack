
import tkinter as tk

# Create window
window = tk.Tk()
window.title("Music Taste & Concert Finder")
window.geometry("500x400")

# Heading
tk.Label(window, text="Music Taste & Concert Finder",
         font=("Arial", 18, "bold")).pack(pady=20)

# Artist
tk.Label(window, text="Favorite Artist").pack()
artist = tk.Entry(window)
artist.pack(pady=5)

# Genre
tk.Label(window, text="Music Genre").pack()
genre = tk.Entry(window)
genre.pack(pady=5)