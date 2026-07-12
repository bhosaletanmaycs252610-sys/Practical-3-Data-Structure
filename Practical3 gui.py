import tkinter as tk
from tkinter import messagebox

# Node Class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# Linked List Class
class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head
        while temp.next:
            temp = temp.next

        temp.next = new_node

    def insert_at_position(self, data, position):
        new_node = Node(data)

        if position == 0:
            new_node.next = self.head
            self.head = new_node
            return

        temp = self.head

        for i in range(position - 1):
            if temp is None:
                return
            temp = temp.next

        if temp is None:
            return

        new_node.next = temp.next
        temp.next = new_node

    def delete_by_value(self, value):
        temp = self.head

        if temp and temp.data == value:
            self.head = temp.next
            return

        prev = None

        while temp:
            if temp.data == value:
                break
            prev = temp
            temp = temp.next

        if temp is None:
            return

        prev.next = temp.next

    def delete_by_index(self, index):
        if self.head is None:
            return

        if index == 0:
            self.head = self.head.next
            return

        temp = self.head

        for i in range(index - 1):
            if temp is None:
                return
            temp = temp.next

        if temp is None or temp.next is None:
            return

        temp.next = temp.next.next

    def display(self):
        temp = self.head
        result = []

        while temp:
            result.append(str(temp.data))
            temp = temp.next

        return " -> ".join(result)


# Create Linked List
ll = LinkedList()


# GUI Functions
def insert_begin():
    try:
        data = int(entry_data.get())
        ll.insert_at_beginning(data)
        show_list()
    except:
        messagebox.showerror("Error", "Enter valid data")


def insert_end():
    try:
        data = int(entry_data.get())
        ll.insert_at_end(data)
        show_list()
    except:
        messagebox.showerror("Error", "Enter valid data")


def insert_position():
    try:
        data = int(entry_data.get())
        pos = int(entry_position.get())
        ll.insert_at_position(data, pos)
        show_list()
    except:
        messagebox.showerror("Error", "Enter valid input")


def delete_value():
    try:
        value = int(entry_data.get())
        ll.delete_by_value(value)
        show_list()
    except:
        messagebox.showerror("Error", "Enter valid value")


def delete_index():
    try:
        index = int(entry_position.get())
        ll.delete_by_index(index)
        show_list()
    except:
        messagebox.showerror("Error", "Enter valid index")


def show_list():
    result = ll.display()

    if result == "":
        display.config(text="Linked List is Empty")
    else:
        display.config(text=result)


# GUI Window
root = tk.Tk()
root.title("Singly Linked List GUI")
root.geometry("600x520")
root.configure(bg="lightgreen")

title = tk.Label(root,
                 text="SINGLY LINKED LIST",
                 font=("Arial", 18, "bold"),
                 bg="lightgreen")
title.pack(pady=10)

tk.Label(root, text="Enter Data", bg="lightgreen").pack()
entry_data = tk.Entry(root)
entry_data.pack()

tk.Label(root, text="Enter Position / Index", bg="lightgreen").pack()
entry_position = tk.Entry(root)
entry_position.pack()

tk.Button(root, text="Insert at Beginning", width=25,
          command=insert_begin).pack(pady=4)

tk.Button(root, text="Insert at End", width=25,
          command=insert_end).pack(pady=4)

tk.Button(root, text="Insert at Position", width=25,
          command=insert_position).pack(pady=4)

tk.Button(root, text="Delete by Value", width=25,
          command=delete_value).pack(pady=4)

tk.Button(root, text="Delete by Index", width=25,
          command=delete_index).pack(pady=4)

tk.Button(root, text="Display List", width=25,
          command=show_list).pack(pady=4)

display = tk.Label(root,
                   text="",
                   font=("Arial", 14),
                   bg="white",
                   width=45,
                   height=4)

display.pack(pady=20)

root.mainloop()
