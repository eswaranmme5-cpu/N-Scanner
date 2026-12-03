import tkinter as tk
from tkinter import messagebox
import subprocess
import ipaddress
import threading

def scan():

    ip = entry.get().strip()

    try:
        address = ipaddress.ip_address(ip)

        if not (address.is_private or address.is_loopback):
            raise ValueError()

    except ValueError:
        messagebox.showerror(
            "Error",
            "Enter a valid private IPv4 address"
        )
        return

    button.config(state="disabled")
    result.delete("1.0", tk.END)
    result.insert(tk.END, "Scanning...\n")

    def run_scan():

        try:
            output = subprocess.run(
                ["nmap", "-sT", "--top-ports", "20", ip],
                capture_output=True,
                text=True,
                timeout=60
            )

            text = output.stdout or output.stderr

            root.after(
                0,
                lambda: show_result(text)
            )

        except Exception as e:
            root.after(
                0,
                lambda err=str(e): show_result(err)
            )

    threading.Thread(
        target=run_scan,
        daemon=True
    ).start()


def show_result(text):

    result.delete("1.0", tk.END)
    result.insert(tk.END, text)
    button.config(state="normal")


root = tk.Tk()
root.title("Simple Nmap Scanner")
root.geometry("600x450")
root.configure(bg="#172033")

title = tk.Label(
    root,
    text="SIMPLE NMAP NETWORK SCANNER",
    font=("Arial", 17, "bold"),
    fg="cyan",
    bg="#172033"
)
title.pack(pady=20)

tk.Label(
    root,
    text="Enter Private IP Address:",
    fg="white",
    bg="#172033"
).pack()

entry = tk.Entry(root, width=30)
entry.pack(pady=10)

entry.insert(0, "127.0.0.1")

button = tk.Button(
    root,
    text="SCAN",
    command=scan,
    bg="green",
    fg="white",
    width=15
)
button.pack(pady=10)

result = tk.Text(
    root,
    height=15,
    width=65,
    bg="black",
    fg="lime"
)
result.pack(pady=10)

root.mainloop()
