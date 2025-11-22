import os
import tkinter as tk
from tkinter import messagebox, font

# User class holds the username detail
class User:
    def __init__(self, name):
        # Initializes a User with a name attribute.
        self.name = name

# Post class manages post data and filename formatting for saving
class Post:
    def __init__(self, username, title, content):
        # Store the author, post title, and content as object attributes.
        self.username = username
        self.title = title
        self.content = content

    # Generate a safe filename to store the post: username_title.txt
    def filename(self):
        # Replace spaces with underscores for both username and title,
        # creating a cross-platform-safe filename for storing the post.
        safe_title = self.title.replace(" ", "_")
        safe_name = self.username.replace(" ", "_")
        return f"{safe_name}_{safe_title}.txt"

# Main MiniBlog desktop application with a styled, interactive GUI
class MiniBlogApp:
    def __init__(self, root):
        # --- Window setup and styles ---
        self.root = root
        self.root.title("MiniBlog - Your Personal Blogging App")

        # Define app color scheme for consistent style
        self.bg_color = "#f0f8ff"      # AliceBlue background for window
        self.entry_bg = "#ffffff"      # White for entry fields
        self.label_fg = "#222222"      # Nearly black for label text
        self.text_fg = "#111111"       # Slightly darker text, for post content
        self.button_bg = "#1e90ff"     # DodgerBlue for buttons
        self.button_fg = "#ffffff"     # White text on buttons
        self.button_hover_bg = "#104e8b" # Darker blue on hover

        # Set main background for the window
        self.root.config(bg=self.bg_color)

        # Define font styles used across UI elements
        self.default_font = ("Segoe UI", 11)
        self.label_font = ("Segoe UI", 11, "bold")

        # --- Input fields and labels ---

        # Name entry
        tk.Label(root, text="Your Name:", bg=self.bg_color, fg=self.label_fg, font=self.label_font) \
          .grid(row=0, column=0, sticky='e', pady=5, padx=5)
        self.entry_name = tk.Entry(root, width=35, bg=self.entry_bg, fg=self.text_fg,
                                  font=self.default_font, relief=tk.FLAT)
        self.entry_name.grid(row=0, column=1, pady=5, padx=10)

        # Post title entry
        tk.Label(root, text="Post Title:", bg=self.bg_color, fg=self.label_fg, font=self.label_font) \
          .grid(row=1, column=0, sticky='e', pady=5, padx=5)
        self.entry_title = tk.Entry(root, width=35, bg=self.entry_bg, fg=self.text_fg,
                                   font=self.default_font, relief=tk.FLAT)
        self.entry_title.grid(row=1, column=1, pady=5, padx=10)

        # Main text content for post
        tk.Label(root, text="Write Your Post Here:", bg=self.bg_color, fg=self.label_fg, font=self.label_font) \
          .grid(row=2, column=0, sticky='ne', pady=5, padx=5)
        self.text_content = tk.Text(root, width=40, height=10, bg=self.entry_bg, fg=self.text_fg,
                                   font=self.default_font, relief=tk.FLAT)
        self.text_content.grid(row=2, column=1, pady=5, padx=10)

        # --- Buttons with hover effects ---

        # Save post button
        self.btn_save = tk.Button(root, text="Save Post", width=15,
                                  bg=self.button_bg, fg=self.button_fg,
                                  font=self.default_font, relief=tk.FLAT,
                                  activebackground=self.button_hover_bg,
                                  activeforeground=self.button_fg,
                                  cursor="hand2",
                                  command=self.save_post)
        self.btn_save.grid(row=3, column=1, sticky='w', pady=10, padx=10)

        # Saved posts label and posts listbox
        tk.Label(root, text="Your Saved Posts:", bg=self.bg_color, fg=self.label_fg, font=self.label_font) \
          .grid(row=4, column=0, sticky='ne', pady=(10,0), padx=5)
        self.listbox_posts = tk.Listbox(root, width=50, height=8,
                                       bg="#e6f2ff", fg=self.text_fg,
                                       font=self.default_font, relief=tk.FLAT,
                                       selectbackground="#6495ed", selectforeground="#ffffff")
        self.listbox_posts.grid(row=4, column=1, pady=(10,5), padx=10)

        # Load/view selected post button
        self.btn_load = tk.Button(root, text="View Selected Post", width=20,
                                  bg=self.button_bg, fg=self.button_fg,
                                  font=self.default_font, relief=tk.FLAT,
                                  activebackground=self.button_hover_bg,
                                  activeforeground=self.button_fg,
                                  cursor="hand2",
                                  command=self.load_post)
        self.btn_load.grid(row=5, column=1, sticky='w', pady=(0,10), padx=10)

        # Enable hover style change for buttons
        self.add_hover(self.btn_save)
        self.add_hover(self.btn_load)

        # On startup, populate the list of saved posts
        self.refresh_post_list()

    # --- Utility methods ---

    # Add a cursor-hover color change to the provided button
    def add_hover(self, button):
        def on_enter(e):
            button.config(bg=self.button_hover_bg)
        def on_leave(e):
            button.config(bg=self.button_bg)
        button.bind("<Enter>", on_enter)  # Mouse enters button area
        button.bind("<Leave>", on_leave)  # Mouse leaves button area

    # Save the entered post (author, title, content) to a file
    def save_post(self):
        # 1. Gather user input from fields
        name = self.entry_name.get().strip()
        title = self.entry_title.get().strip()
        content = self.text_content.get("1.0", tk.END).strip()

        # 2. Validate all fields are filled
        if not name or not title or not content:
            messagebox.showerror("Oops!", "Please make sure all fields are filled in before saving.")
            return

        # 3. Create a User and a Post object
        user = User(name)
        post = Post(user.name, title, content)

        try:
            # 4. Write post data to a uniquely named .txt file
            with open(post.filename(), "w", encoding="utf-8") as f:
                f.write(f"Author: {post.username}\n")
                f.write(f"Title: {post.title}\n")
                f.write(f"\n{post.content}\n")

            # Notify user of success
            messagebox.showinfo("Success!", "Your post was saved successfully.")

            # 5. Clear out the entry fields for new posts
            self.entry_title.delete(0, tk.END)
            self.text_content.delete("1.0", tk.END)

            # 6. Update the sidebar list of posts
            self.refresh_post_list()

        except Exception as e:
            messagebox.showerror("Save Error", f"Sorry, we couldn't save your post:\n{e}")

    # Populate the listbox with filenames of saved posts in the current folder
    def refresh_post_list(self):
        self.listbox_posts.delete(0, tk.END)
        for fname in sorted(os.listdir('.')):
            # Only add .txt files with an underscore in the name (our naming convention)
            if fname.endswith('.txt') and '_' in fname:
                self.listbox_posts.insert(tk.END, fname)

    # When the user selects a post and clicks "View", open a new window with its content
    def load_post(self):
        try:
            sel = self.listbox_posts.curselection()
            if not sel:
                # Make sure a selection has been made, else warn user
                messagebox.showwarning("No Post Selected", "Please select a post from the list to view.")
                return

            fname = self.listbox_posts.get(sel[0])  # Get selected filename
            # Open and read all lines of that file
            with open(fname, "r", encoding="utf-8") as f:
                lines = f.readlines()

            # Open a new window to display the post in a read-only text area
            post_window = tk.Toplevel(self.root)
            post_window.title(f"Viewing: {fname.replace('_', ' ').replace('.txt','').title()}")
            post_window.config(bg=self.bg_color)

            # Add styled Text widget for post display
            text_area = tk.Text(post_window, wrap=tk.WORD, width=60, height=20,
                                bg="#e6f2ff", fg=self.text_fg,
                                font=self.default_font, relief=tk.FLAT)
            text_area.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)

            # Attach a vertical scrollbar to the text area
            scrollbar = tk.Scrollbar(post_window, command=text_area.yview)
            scrollbar.pack(side=tk.RIGHT, fill=tk.Y, pady=10)
            text_area.config(yscrollcommand=scrollbar.set)

            for line in lines:
                text_area.insert(tk.END, line)

            text_area.config(state=tk.DISABLED)  # Make the text area read-only

        except FileNotFoundError:
            messagebox.showerror("File Not Found", "Could not find the selected post file.")
            self.refresh_post_list()
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred while loading the post:\n{e}")

# Create application window and start event loop
if __name__ == "__main__":
    root = tk.Tk()
    app = MiniBlogApp(root)
    root.mainloop()
