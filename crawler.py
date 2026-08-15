import re
import tkinter as tk
from tkinter import ttk, messagebox
import requests

def extract_links():
    url = url_input.get().strip()
    if not url:
        messagebox.showwarning("Warning", "Please enter a valid URL.")
        return
    
    # Reset UI elements
    status_label.config(text="Scanning...", fg="#61afef")
    progress_bar.start(10)
    listbox.delete(0, tk.END)
    root.update()
    
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status() 
        
        html_content = response.text
        links = re.findall(r'href=["\'](https?://[^"\']+)["\']', html_content)
        unique_links = list(set(links))
        
        # Display links in the window
        for link in unique_links:
            listbox.insert(tk.END, f" 🔗 {link}")
            
        status_label.config(text=f"Success! Found {len(unique_links)} links.", fg="#98c379")
        
    except requests.exceptions.RequestException as e:
        status_label.config(text="Error fetching page", fg="#e06c75")
        messagebox.errorcall("Error", f"Could not retrieve URL:\n{e}")
        
    finally:
        progress_bar.stop()

# --- Dark Mode Modern UI Setup ---
root = tk.Tk()
root.title("Google Developer Path - Web Crawler v1.0")
root.geometry("650x500")
root.configure(bg="#1e1e24")

# Styling
style = ttk.Style()
style.theme_use("clam")
style.configure("TProgressbar", thickness=8, troughcolor="#282c34", background="#61afef")

# Header
header = tk.Label(root, text="Web Link Crawler", font=("Segoe UI", 16, "bold"), bg="#1e1e24", fg="#abb2bf")
header.pack(pady=15)

# Input Frame
input_frame = tk.Frame(root, bg="#1e1e24")
input_frame.pack(pady=5, fill="x", px=20)

url_label = tk.Label(input_frame, text="Target URL:", font=("Segoe UI", 10), bg="#1e1e24", fg="#abb2bf")
url_label.pack(side="left", px=5)

url_input = tk.Entry(input_frame, font=("Segoe UI", 11), bg="#282c34", fg="#efefef", insertbackground="white", bd=1, relief="flat")
url_input.pack(side="left", fill="x", expand=True, px=5)
url_input.insert(0, "https://wikipedia.org")

# Start Button (Modern Accent Color)
crawl_button = tk.Button(input_frame, text="Scan Now", font=("Segoe UI", 10, "bold"), bg="#98c379", fg="#1e1e24", activebackground="#a3cf86", activeforeground="#1e1e24", bd=0, relief="flat", px=15, py=3, command=extract_links)
crawl_button.pack(side="right", px=5)

# Progress Bar
progress_bar = ttk.Progressbar(root, mode="indeterminate", style="TProgressbar")
progress_bar.pack(fill="x", px=25, pady=10)

# Status Label
status_label = tk.Label(root, text="Ready", font=("Segoe UI", 9, "italic"), bg="#1e1e24", fg="#5c6370")
status_label.pack(anchor="w", px=25)

# Output List with Scrollbar
list_frame = tk.Frame(root, bg="#1e1e24")
list_frame.pack(fill="both", expand=True, px=25, pady=10)

scrollbar = tk.Scrollbar(list_frame, orient="vertical")
listbox = tk.Listbox(list_frame, font=("Consolas", 10), bg="#282c34", fg="#abb2bf", selectbackground="#3e4452", highlightthickness=0, bd=0, yscrollcommand=scrollbar.set)

scrollbar.config(command=listbox.yview)
scrollbar.pack(side="right", fill="y")
listbox.pack(side="left", fill="both", expand=True)

root.mainloop()
