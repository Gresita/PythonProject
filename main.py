import customtkinter as ctk
import tkinter as tk
import csv
import os

# Klasa kryesore për aplikacionin e redaktimit të skedarëve
class FileEditorApp:
    def __init__(self, master):
        self.master = master
        self.master.title("File Editor")
        self.master.geometry("800x600")
        self.master.configure(bg='#ffffff')
        self.selected_courses = set()
        self.selected_courses_sorted = []
        self.course_list = []
        self.create_widgets()

    # Krijon widget-et e ndërfaqes grafike
    def create_widgets(self):
        self.file_path_label = ctk.CTkLabel(self.master, text="Enter the file path:", fg_color='#ffffff')
        self.file_path_label.grid(row=0, column=0, padx=10, pady=5, sticky="w")
        self.file_path_entry = ctk.CTkEntry(self.master, width=400)
        self.file_path_entry.grid(row=0, column=1, padx=10, pady=5, sticky="w")
        self.year_label = ctk.CTkLabel(self.master, text="Year:", fg_color='#ffffff')
        self.year_label.grid(row=1, column=0, padx=10, pady=5, sticky="w")
        self.year_combobox = ctk.CTkOptionMenu(self.master, values=["","1", "2", "3", "4", "5"], width=120)
        self.year_combobox.grid(row=1, column=1, padx=10, pady=5, sticky="w")
        self.department_label = ctk.CTkLabel(self.master, text="Department:", fg_color='#ffffff')
        self.department_label.grid(row=2, column=0, padx=10, pady=5, sticky="w")
        self.department_entry = ctk.CTkEntry(self.master, width=200)
        self.department_entry.grid(row=2, column=1, padx=10, pady=5, sticky="w")
        self.button_frame = ctk.CTkFrame(self.master)
        self.button_frame.grid(row=3, column=0, columnspan=2, padx=30, pady=5, sticky="w")
        self.display_button = ctk.CTkButton(self.button_frame, text="Display", command=self.shfaq)
        self.display_button.grid(row=0, column=0, padx=15, pady=5)
        self.clear_button = ctk.CTkButton(self.button_frame, text="Clear All", command=self.pastro)
        self.clear_button.grid(row=0, column=1, padx=15, pady=5)
        self.save_button = ctk.CTkButton(self.button_frame, text="Save", command=self.ruaj)
        self.save_button.grid(row=0, column=2, padx=15, pady=5)
        self.warnings_label = ctk.CTkLabel(self.master, text="Warnings:", fg_color='#ffffff')
        self.warnings_label.grid(row=4, column=0, padx=10, pady=25, sticky="w")
        self.warnings_text = ctk.CTkTextbox(self.master, height=50, width=350)
        self.warnings_text.grid(row=5, column=0, padx=0, pady=25)
        self.courses_label = ctk.CTkLabel(self.master, text="Courses:", fg_color='#ffffff')
        self.courses_label.grid(row=4, column=1, padx=10, pady=5, sticky="w")
        self.courses_listbox = tk.Listbox(self.master, height=10, width=50, selectmode='multiple')
        self.courses_listbox.grid(row=5, column=1, padx=0, pady=5)
        self.courses_listbox.bind("<<ListboxSelect>>", self.selektimi_kursit)
        self.timetable_label = ctk.CTkLabel(self.master, text="Timetable:", fg_color='#ffffff')
        self.timetable_label.grid(row=6, column=0, padx=10, pady=5, sticky="w")
        self.timetable_text = ctk.CTkTextbox(self.master, height=150, width=350)
        self.timetable_text.grid(row=7, column=0, padx=0, pady=5)

    # Thërret metodat për të shfaqur të dhënat
    def shfaq(self):
        data_handler = DataHandler(self)
        data_handler.display_data()

    # Thërret metodat për të pastruar të gjitha fushat
    def pastro(self):
        field_handler = FieldHandler(self)
        field_handler.clear_all()

    # Thërret metodat për të ruajtur të dhënat
    def ruaj(self):
        data_handler = DataHandler(self)
        data_handler.save()

    # Thërret metodat për të trajtuar përzgjedhjen e kurseve
    def selektimi_kursit(self, event):
        selection_handler = SelectionHandler(self)
        selection_handler.on_select(event)

    # Thërret metodat për të përditësuar tekstin e orarit
    def update_timetable(self):
        timetable_handler = TimetableHandler(self)
        timetable_handler.update()

    def run(self):
        self.master.mainloop()



if __name__ == "__main__":
    root = ctk.CTk()
    app = FileEditorApp(root)
    app.run()
