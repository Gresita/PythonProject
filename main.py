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

# Kjo klasë trajton leximin dhe shfaqjen e të dhënave nga skedari, si dhe ruajtjen e të dhënave të përzgjedhura
class DataHandler:
    def __init__(self, app):
        self.app = app

    def display_data(self):
        file_path = self.app.file_path_entry.get().replace('\\', '/')
        if not file_path:
            self.app.warnings_text.delete("1.0", tk.END)
            self.app.warnings_text.insert(tk.END, "No file path provided.")
            return
        if os.path.isfile(file_path):
            try:
                with open(file_path, 'r') as csv_file:
                    csv_reader = csv.reader(csv_file)
                    self.app.course_list = [row for row in csv_reader]
                if not self.app.course_list:
                    self.app.warnings_text.delete("1.0", tk.END)
                    self.app.warnings_text.insert(tk.END, "The file is empty.")
                    return
                headers = self.app.course_list[0]
                rows = self.app.course_list[1:]
                selected_year = self.app.year_combobox.get()
                selected_code = self.app.department_entry.get().upper() + " "
                filtered_data = self.filter_courses(rows, selected_year, selected_code)
                self.app.warnings_text.delete("1.0", tk.END)
                self.app.courses_listbox.delete(0, tk.END)
                for course in filtered_data:
                    course_info = f"Code: {course[0]}, Department: {course[1]}, Year: {course[2]}, Time: {course[3] if len(course) > 3 else 'N/A'}"
                    self.app.courses_listbox.insert(tk.END, course_info)
            except Exception as e:
                self.app.warnings_text.delete("1.0", tk.END)
                self.app.warnings_text.insert(tk.END, f"Error reading file: {e}")
        else:
            self.app.warnings_text.delete("1.0", tk.END)
            self.app.warnings_text.insert(tk.END, "File not found.")

    def filter_courses(self, rows, selected_year, selected_code):
        filtered_data = []
        for course in rows:
            if selected_year and selected_code.strip():
                if course[0].startswith(selected_code) and int(course[0].split()[1]) // 100 == int(selected_year):
                    filtered_data.append(course)
            elif selected_year:
                if int(course[0].split()[1]) // 100 == int(selected_year):
                    filtered_data.append(course)
            elif selected_code.strip():
                if course[0].startswith(selected_code):
                    filtered_data.append(course)
            else:
                filtered_data = rows
        return filtered_data

    def save(self):
        if not self.app.selected_courses_sorted:
            self.app.warnings_text.delete("1.0", tk.END)
            self.app.warnings_text.insert(tk.END, "No courses to save.")
            return
        with open("timetable.csv", 'w', newline='') as csv_file:
            csv_writer = csv.writer(csv_file)
            csv_writer.writerow(["Code", "Department", "Year", "Time"])
            for course in self.app.selected_courses_sorted:
                course_details = course.split(", ")
                csv_writer.writerow([detail.split(": ")[-1] for detail in course_details])
        self.app.warnings_text.delete("1.0", tk.END)
        self.app.warnings_text.insert(tk.END, "Timetable saved to timetable.csv")

# Kjo klasë trajton pastrimin e të gjitha fushave në ndërfaqe
class FieldHandler:
    def __init__(self, app):
        self.app = app

    def clear_all(self):
        self.app.warnings_text.delete("1.0", tk.END)
        self.app.courses_listbox.delete(0, tk.END)
        self.app.timetable_text.delete("1.0", tk.END)
        self.app.selected_courses.clear()
        self.app.selected_courses_sorted.clear()

# Kjo klasë trajton logjikën e përzgjedhjes së kurseve nga lista, përfshirë kontrollin për duplikime dhe konflikte në orare
class SelectionHandler:
    def __init__(self, app):
        self.app = app

    def on_select(self, event):
        selected_indices = self.app.courses_listbox.curselection()
        selected_courses = [self.app.courses_listbox.get(i) for i in selected_indices]
        
        duplicate_courses = self.find_duplicates(selected_courses)
        if duplicate_courses:
            self.handle_duplicates(duplicate_courses, selected_indices)
            return

        if self.exceeds_course_limit(selected_courses):
            self.app.warnings_text.delete("1.0", tk.END)
            self.app.warnings_text.insert(tk.END, "You can only select up to 6 courses.\n")
            self.app.courses_listbox.selection_clear(selected_indices[-1])
            return

        time_conflicts = self.find_time_conflicts(selected_courses)
        if time_conflicts:
            self.handle_time_conflicts(time_conflicts, selected_indices)
            return

        self.app.selected_courses.update(set(selected_courses))
        self.app.selected_courses_sorted = sorted(self.app.selected_courses)
        self.app.update_timetable()

    def find_duplicates(self, selected_courses):
        duplicate_courses = []
        for course in selected_courses:
            course_name = course.split(", ")[0].split(": ")[-1]
            if course_name in self.app.selected_courses:
                duplicate_courses.append(course_name)
        return duplicate_courses

    def handle_duplicates(self, duplicate_courses, selected_indices):
        self.app.warnings_text.delete("1.0", tk.END)
        self.app.warnings_text.insert(tk.END, f"You have already selected the following course(s): {', '.join(duplicate_courses)}\n")
        for index in selected_indices[::-1]:
            course_name = self.app.courses_listbox.get(index).split(", ")[0].split(": ")[-1]
            if course_name in duplicate_courses:
                self.app.courses_listbox.selection_clear(index)

    def exceeds_course_limit(self, selected_courses):
        return len(self.app.selected_courses | set(selected_courses)) > 6

    def find_time_conflicts(self, selected_courses):
        times = [course.split(", Time: ")[-1] for course in selected_courses]
        time_conflicts = []
        for i in range(len(times)):
            for j in range(i + 1, len(times)):
                if times[i] == times[j] and times[i] != 'N/A':
                    course1 = self.app.courses_listbox.get(i).split(", ")[0].split(": ")[-1]
                    course2 = self.app.courses_listbox.get(j).split(", ")[0].split(": ")[-1]
                    time_conflicts.append((course1, course2))
        return time_conflicts

    def handle_time_conflicts(self, time_conflicts, selected_indices):
        self.app.warnings_text.delete("1.0", tk.END)
        self.app.warnings_text.insert(tk.END, "The following courses have a time conflict:\n")
        for course1, course2 in time_conflicts:
            self.app.warnings_text.insert(tk.END, f"{course1} and {course2}\n")
        for index in selected_indices[::-1]:
            course_name = self.app.courses_listbox.get(index).split(", ")[0].split(": ")[-1]
            if any(course_name in conflict for conflict in time_conflicts):
                self.app.courses_listbox.selection_clear(index)

# Kjo klasë trajton përditësimin e tekstit të orarit në ndërfaqe
class TimetableHandler:
    def __init__(self, app):
        self.app = app

    def update(self):
        self.app.timetable_text.delete("1.0", tk.END)
        for course in self.app.selected_courses_sorted:
            course_code = course.split(",")[0].split(": ")[-1]
            self.app.timetable_text.insert(tk.END, f"added: {course_code}\n")

if __name__ == "__main__":
    root = ctk.CTk()
    app = FileEditorApp(root)
    app.run()
