import os
import django
from tkinter import *
from tkinter import messagebox

# -----------------------------
# Django Environment Setup
# -----------------------------
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'crudsite.settings')
django.setup()

from users.models import User
# -----------------------------
# Tkinter GUI Setup
# -----------------------------
root = Tk()
root.title("Django + Tkinter CRUD")
root.geometry("400x350")
root.configure(bg="#f4f4f4")

# -----------------------------
# Functions for CRUD Operations
# -----------------------------
def insert_user():
    user_id = entry_id.get()
    name = entry_name.get()
    if not user_id or not name:
        messagebox.showwarning("Warning", "Please fill all fields.")
        return
    try:
        # Create new user (id field must match Django model)
        User.objects.create(id=user_id, name=name)
        messagebox.showinfo("Success", f"User '{name}' added successfully!")
        entry_id.delete(0, END)
        entry_name.delete(0, END)
    except Exception as e:
        messagebox.showerror("Error", f"Failed to insert user:\n{e}")

def list_users():
    users = User.objects.all()
    if not users:
        messagebox.showinfo("Users", "No users found.")
        return
    info = "\n".join([f"ID: {u.id}, Name: {u.name}" for u in users])
    messagebox.showinfo("User List", info)

def delete_user():
    user_id = entry_id.get()
    if not user_id:
        messagebox.showwarning("Warning", "Please enter a User ID to delete.")
        return
    try:
        user = User.objects.get(id=user_id)
        user.delete()
        messagebox.showinfo("Deleted", f"User with ID {user_id} deleted.")
        entry_id.delete(0, END)
        entry_name.delete(0, END)
    except User.DoesNotExist:
        messagebox.showerror("Error", "User not found.")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to delete user:\n{e}")

def update_user():
    user_id = entry_id.get()
    name = entry_name.get()
    if not user_id or not name:
        messagebox.showwarning("Warning", "Please fill all fields to update.")
        return
    try:
        user = User.objects.get(id=user_id)
        user.name = name
        user.save()
        messagebox.showinfo("Updated", f"User ID {user_id} updated successfully.")
        entry_id.delete(0, END)
        entry_name.delete(0, END)
    except User.DoesNotExist:
        messagebox.showerror("Error", "User not found.")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to update user:\n{e}")

def exit_app():
    if messagebox.askyesno("Exit", "Are you sure you want to exit?"):
        root.destroy()

# -----------------------------
# UI Labels and Entry Fields
# -----------------------------
Label(root, text="User ID:", bg="#f4f4f4").grid(row=0, column=0, padx=10, pady=10, sticky=W)
entry_id = Entry(root, width=30)
entry_id.grid(row=0, column=1, padx=10)

Label(root, text="Name:", bg="#f4f4f4").grid(row=1, column=0, padx=10, pady=10, sticky=W)
entry_name = Entry(root, width=30)
entry_name.grid(row=1, column=1, padx=10)

# -----------------------------
# Buttons
# -----------------------------
Button(root, text="Insert", width=10, bg="#4CAF50", fg="white", command=insert_user).grid(row=2, column=0, padx=10, pady=10)
Button(root, text="List", width=10, bg="#2196F3", fg="white", command=list_users).grid(row=2, column=1, padx=10, pady=10)
Button(root, text="Delete", width=10, bg="#f44336", fg="white", command=delete_user).grid(row=3, column=0, padx=10, pady=10)
Button(root, text="Update", width=10, bg="#FF9800", fg="white", command=update_user).grid(row=3, column=1, padx=10, pady=10)
Button(root, text="Exit", width=10, bg="#9C27B0", fg="white", command=exit_app).grid(row=4, column=0, columnspan=2, pady=20)

root.mainloop()
