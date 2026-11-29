
import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from contextlib import closing
#### IN here we make a beautiful design about the Hospital.


DB = "hospital.db"

def initialize_database():
    with closing(sqlite3.connect(DB)) as conn:
        conn.execute("PRAGMA foreign_keys = ON")
        with conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS patients (
                    patient_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    phone TEXT NOT NULL UNIQUE,
                    gender TEXT NOT NULL
                )
            """)

            conn.execute("""
                CREATE TABLE IF NOT EXISTS doctors (
                    doctor_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    specialization TEXT NOT NULL
                )
            """)

            conn.execute("""
                CREATE TABLE IF NOT EXISTS appointments (
                    appointment_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    patient_id INTEGER NOT NULL,
                    doctor_id INTEGER NOT NULL,
                    appointment_date TEXT NOT NULL,
                    appointment_time TEXT NOT NULL,
                    reason TEXT NOT NULL,
                    status TEXT NOT NULL DEFAULT 'Booked',
                    FOREIGN KEY(patient_id)
                        REFERENCES patients(patient_id),
                    FOREIGN KEY(doctor_id)
                        REFERENCES doctors(doctor_id),
                    UNIQUE(doctor_id, appointment_date, appointment_time)
                )
            """)


def execute_query(query, parameters=()):
    with closing(sqlite3.connect(DB)) as conn:
        conn.execute("PRAGMA foreign_keys = ON")
        with conn:
            cursor = conn.execute(query, parameters)
            return cursor.lastrowid


def fetch_all(query, parameters=()):
    with closing(sqlite3.connect(DB)) as conn:
        conn.execute("PRAGMA foreign_keys = ON")
        return conn.execute(query, parameters).fetchall()


class HospitalAppointment:

    def __init__(self, root):
        self.root = root
        self.root.title("Hospital Appointment System")
        self.root.geometry("1100x700")
        self.root.configure(bg="#ADD8E6")
        self.root.minsize(950, 600)

        self.selected_id = None

        self.create_interface()
        self.load_patients()
        self.load_doctors()
        self.refresh_appointments()


    def create_interface(self):

        header = tk.Frame(self.root, bg="#183153", pady=15)
        header.pack(fill="x")

        tk.Label(
            header,
            text="HOSPITAL APPOINTMENT MANAGEMENT SYSTEM",
            font=("Arial", 19, "bold"),
            bg="#183153",
            fg="white"
        ).pack()

        # Patient and appointment form

        form = tk.LabelFrame(
            self.root,
            text="Appointment Information",
            padx=15,
            pady=15
        )
        form.pack(fill="x", padx=15, pady=10)

        tk.Label(form, text="Patient").grid(
            row=0, column=0, sticky="w", pady=8
        )

        self.patient_box = ttk.Combobox(
            form, state="readonly", width=30
        )
        self.patient_box.grid(row=0, column=1, padx=10)

        tk.Label(form, text="Doctor").grid(
            row=0, column=2, sticky="w"
        )

        self.doctor_box = ttk.Combobox(
            form, state="readonly", width=30
        )
        self.doctor_box.grid(row=0, column=3, padx=10)

        tk.Label(form, text="Date (YYYY-MM-DD)").grid(
            row=1, column=0, sticky="w", pady=8
        )

        self.date_entry = tk.Entry(form, width=33)
        self.date_entry.grid(row=1, column=1, padx=10)

        tk.Label(form, text="Time (HH:MM)").grid(
            row=1, column=2, sticky="w"
        )

        self.time_entry = tk.Entry(form, width=33)
        self.time_entry.grid(row=1, column=3, padx=10)

        tk.Label(form, text="Reason").grid(
            row=2, column=0, sticky="w", pady=8
        )

        self.reason_entry = tk.Entry(form, width=33)
        self.reason_entry.grid(row=2, column=1, padx=10)

        tk.Label(form, text="Status").grid(
            row=2, column=2, sticky="w"
        )

        self.status_box = ttk.Combobox(
            form,
            values=["Booked", "Completed", "Cancelled", "No Show"],
            state="readonly",
            width=30
        )
        self.status_box.grid(row=2, column=3, padx=10)
        self.status_box.set("Booked")

        # Buttons

        buttons = tk.Frame(self.root)
        buttons.pack(pady=8)

        tk.Button(
            buttons,
            text="Book Appointment",
            command=self.add_appointment,
            bg="green",
            fg="white",
            width=17
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            buttons,
            text="Update",
            command=self.update_appointment,
            width=12
        ).grid(row=0, column=1, padx=5)

        tk.Button(
            buttons,
            text="Cancel Appointment",
            command=self.cancel_appointment,
            bg="red",
            fg="white",
            width=18
        ).grid(row=0, column=2, padx=5)

        tk.Button(
            buttons,
            text="Delete",
            command=self.delete_appointment,
            width=12
        ).grid(row=0, column=3, padx=5)

        tk.Button(
            buttons,
            text="Clear",
            command=self.clear_form,
            width=12
        ).grid(row=0, column=4, padx=5)

        # Patient registration

        patient_frame = tk.LabelFrame(
            self.root,
            text="Register New Patient",
            padx=10,
            pady=10
        )
        patient_frame.pack(fill="x", padx=15, pady=5)

        tk.Label(patient_frame, text="Name").grid(
            row=0, column=0
        )

        self.new_patient_name = tk.Entry(
            patient_frame, width=25
        )
        self.new_patient_name.grid(row=0, column=1, padx=5)

        tk.Label(patient_frame, text="Phone").grid(
            row=0, column=2
        )

        self.new_patient_phone = tk.Entry(
            patient_frame, width=20
        )
        self.new_patient_phone.grid(row=0, column=3, padx=5)

        tk.Label(patient_frame, text="Gender").grid(
            row=0, column=4
        )

        self.new_patient_gender = ttk.Combobox(
            patient_frame,
            values=["Male", "Female", "Other"],
            state="readonly",
            width=12
        )
        self.new_patient_gender.grid(row=0, column=5, padx=5)

        tk.Button(
            patient_frame,
            text="Register Patient",
            command=self.register_patient,
            bg="#2674B8",
            fg="white"
        ).grid(row=0, column=6, padx=5)

        # Doctor registration

        doctor_frame = tk.LabelFrame(
            self.root,
            text="Register New Doctor",
            padx=10,
            pady=10
        )
        doctor_frame.pack(fill="x", padx=15, pady=5)

        tk.Label(doctor_frame, text="Doctor Name").grid(
            row=0, column=0
        )

        self.new_doctor_name = tk.Entry(
            doctor_frame, width=25
        )
        self.new_doctor_name.grid(row=0, column=1, padx=5)

        tk.Label(doctor_frame, text="Specialization").grid(
            row=0, column=2
        )

        self.new_doctor_specialization = tk.Entry(
            doctor_frame, width=25
        )
        self.new_doctor_specialization.grid(
            row=0, column=3, padx=5
        )

        tk.Button(
            doctor_frame,
            text="Register Doctor",
            command=self.register_doctor,
            bg="#2674B8",
            fg="white"
        ).grid(row=0, column=4, padx=5)

        # Search

        search_frame = tk.LabelFrame(
            self.root,
            text="Search Appointments",
            padx=10,
            pady=8
        )
        search_frame.pack(fill="x", padx=15, pady=5)

        self.search_entry = tk.Entry(search_frame, width=35)
        self.search_entry.pack(side="left", padx=5)

        tk.Button(
            search_frame,
            text="Search",
            command=self.search_appointments
        ).pack(side="left", padx=5)

        tk.Button(
            search_frame,
            text="Show All",
            command=self.refresh_appointments
        ).pack(side="left", padx=5)

        # Appointment table

        table_frame = tk.LabelFrame(
            self.root,
            text="Appointment Records",
            padx=10,
            pady=10
        )
        table_frame.pack(
            fill="both", expand=True,
            padx=15, pady=10
        )

        columns = (
            "ID", "Patient", "Doctor",
            "Date", "Time", "Reason", "Status"
        )

        self.tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        for column in columns:
            self.tree.heading(column, text=column)
            self.tree.column(column, width=130)

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.tree.yview
        )

        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(
            side="left", fill="both", expand=True
        )

        scrollbar.pack(side="right", fill="y")

        self.tree.bind(
            "<<TreeviewSelect>>",
            self.select_appointment
        )

    def load_patients(self):

        rows = fetch_all(
            "SELECT patient_id, name FROM patients ORDER BY name"
        )

        self.patient_data = {
            f"{row[0]} - {row[1]}": row[0]
            for row in rows
        }

        self.patient_box["values"] = list(self.patient_data.keys())

    def load_doctors(self):

        rows = fetch_all(
            "SELECT doctor_id, name, specialization FROM doctors ORDER BY name"
        )

        self.doctor_data = {
            f"{row[0]} - {row[1]} ({row[2]})": row[0]
            for row in rows
        }

        self.doctor_box["values"] = list(self.doctor_data.keys())


    def register_patient(self):

        name = self.new_patient_name.get().strip()
        phone = self.new_patient_phone.get().strip()
        gender = self.new_patient_gender.get().strip()

        if not name or not phone or not gender:
            messagebox.showwarning(
                "Validation",
                "Fill in all patient fields."
            )
            return

        try:
            execute_query(
                """
                INSERT INTO patients (name, phone, gender)
                VALUES (?, ?, ?)
                """,
                (name, phone, gender)
            )

            messagebox.showinfo(
                "Success", "Patient registered successfully."
            )

            self.new_patient_name.delete(0, tk.END)
            self.new_patient_phone.delete(0, tk.END)
            self.new_patient_gender.set("")

            self.load_patients()

        except sqlite3.IntegrityError:
            messagebox.showerror(
                "Error",
                "This phone number is already registered."
            )

        except sqlite3.Error as e:
            messagebox.showerror("Database Error", str(e))


    def register_doctor(self):

        name = self.new_doctor_name.get().strip()
        specialization = self.new_doctor_specialization.get().strip()

        if not name or not specialization:
            messagebox.showwarning(
                "Validation",
                "Fill in all doctor fields."
            )
            return

        try:
            execute_query(
                """
                INSERT INTO doctors (name, specialization)
                VALUES (?, ?)
                """,
                (name, specialization)
            )

            messagebox.showinfo(
                "Success", "Doctor registered successfully."
            )

            self.new_doctor_name.delete(0, tk.END)
            self.new_doctor_specialization.delete(0, tk.END)

            self.load_doctors()

        except sqlite3.Error as e:
            messagebox.showerror("Database Error", str(e))


    def get_form_data(self):

        patient = self.patient_box.get()
        doctor = self.doctor_box.get()
        date = self.date_entry.get().strip()
        time = self.time_entry.get().strip()
        reason = self.reason_entry.get().strip()
        status = self.status_box.get()

        if not all([patient, doctor, date, time, reason, status]):
            messagebox.showwarning(
                "Validation",
                "Please complete all appointment fields."
            )
            return None

        try:
            from datetime import datetime

            datetime.strptime(date, "%Y-%m-%d")
            datetime.strptime(time, "%H:%M")

        except ValueError:
            messagebox.showerror(
                "Invalid Date or Time",
                "Use YYYY-MM-DD for date and HH:MM for time."
            )
            return None

        return (
            self.patient_data[patient],
            self.doctor_data[doctor],
            date,
            time,
            reason,
            status
        )


    def add_appointment(self):

        data = self.get_form_data()

        if data is None:
            return

        try:
            execute_query(
                """
                INSERT INTO appointments
                (patient_id, doctor_id, appointment_date,
                 appointment_time, reason, status)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                data
            )

            messagebox.showinfo(
                "Success",
                "Appointment booked successfully."
            )

            self.clear_form()
            self.refresh_appointments()

        except sqlite3.IntegrityError:
            messagebox.showerror(
                "Booking Error",
                "This doctor already has an appointment "
                "at that date and time."
            )

        except sqlite3.Error as e:
            messagebox.showerror("Database Error", str(e))


    def refresh_appointments(self):

        self.search_entry.delete(0, tk.END)
        self.load_appointments()

    def load_appointments(self, keyword=""):

        for item in self.tree.get_children():
            self.tree.delete(item)

        try:
            rows = fetch_all(
                """
                SELECT
                    a.appointment_id,
                    p.name,
                    d.name,
                    a.appointment_date,
                    a.appointment_time,
                    a.reason,
                    a.status
                FROM appointments a
                JOIN patients p ON a.patient_id = p.patient_id
                JOIN doctors d ON a.doctor_id = d.doctor_id
                WHERE p.name LIKE ?
                   OR d.name LIKE ?
                   OR a.appointment_date LIKE ?
                   OR a.status LIKE ?
                ORDER BY a.appointment_date, a.appointment_time
                """,
                tuple([f"%{keyword}%"] * 4)
            )

            for row in rows:
                self.tree.insert("", "end", values=row)

        except sqlite3.Error as e:
            messagebox.showerror("Database Error", str(e))


    def search_appointments(self):

        keyword = self.search_entry.get().strip()
        self.load_appointments(keyword)


    def select_appointment(self, event):

        selected = self.tree.selection()

        if not selected:
            return

        values = self.tree.item(
            selected[0], "values"
        )

        self.selected_id = int(values[0])

        patient_key = next(
            (k for k, v in self.patient_data.items()
             if v == self.get_patient_id(values[0])),
            ""
        )

        doctor_key = next(
            (k for k, v in self.doctor_data.items()
             if k.split(" - ")[1].split(" (")[0] == values[2]),
            ""
        )

        self.patient_box.set(patient_key)
        self.doctor_box.set(doctor_key)

        self.date_entry.delete(0, tk.END)
        self.date_entry.insert(0, values[3])

        self.time_entry.delete(0, tk.END)
        self.time_entry.insert(0, values[4])

        self.reason_entry.delete(0, tk.END)
        self.reason_entry.insert(0, values[5])

        self.status_box.set(values[6])

    def get_patient_id(self, appointment_id):

        rows = fetch_all(
            "SELECT patient_id FROM appointments WHERE appointment_id=?",
            (appointment_id,)
        )

        return rows[0][0] if rows else None


    def update_appointment(self):

        if self.selected_id is None:
            messagebox.showwarning(
                "Selection",
                "Select an appointment first."
            )
            return

        data = self.get_form_data()

        if data is None:
            return

        try:
            execute_query(
                """
                UPDATE appointments
                SET patient_id=?,
                    doctor_id=?,
                    appointment_date=?,
                    appointment_time=?,
                    reason=?,
                    status=?
                WHERE appointment_id=?
                """,
                data + (self.selected_id,)
            )

            messagebox.showinfo(
                "Success",
                "Appointment updated successfully."
            )

            self.clear_form()
            self.refresh_appointments()

        except sqlite3.IntegrityError:
            messagebox.showerror(
                "Booking Error",
                "This doctor already has another appointment "
                "at that date and time."
            )

        except sqlite3.Error as e:
            messagebox.showerror("Database Error", str(e))


    def cancel_appointment(self):

        if self.selected_id is None:
            messagebox.showwarning(
                "Selection",
                "Select an appointment first."
            )
            return

        try:
            execute_query(
                """
                UPDATE appointments
                SET status='Cancelled'
                WHERE appointment_id=?
                """,
                (self.selected_id,)
            )

            messagebox.showinfo(
                "Success",
                "Appointment cancelled."
            )

            self.clear_form()
            self.refresh_appointments()

        except sqlite3.Error as e:
            messagebox.showerror("Database Error", str(e))


    def delete_appointment(self):

        if self.selected_id is None:
            messagebox.showwarning(
                "Selection",
                "Select an appointment first."
            )
            return

        confirm = messagebox.askyesno(
            "Confirm",
            "Delete this appointment permanently?"
        )

        if confirm:
            try:
                execute_query(
                    "DELETE FROM appointments WHERE appointment_id=?",
                    (self.selected_id,)
                )

                messagebox.showinfo(
                    "Success",
                    "Appointment deleted successfully."
                )

                self.clear_form()
                self.refresh_appointments()

            except sqlite3.Error as e:
                messagebox.showerror("Database Error", str(e))

    def clear_form(self):

        self.selected_id = None

        self.patient_box.set("")
        self.doctor_box.set("")
        self.date_entry.delete(0, tk.END)
        self.time_entry.delete(0, tk.END)
        self.reason_entry.delete(0, tk.END)
        self.status_box.set("Booked")

        for item in self.tree.selection():
            self.tree.selection_remove(item)

if __name__ == "__main__":

    try:
        initialize_database()

        root = tk.Tk()
        app = HospitalAppointment(root)
        root.mainloop()

    except sqlite3.Error as e:
        root = tk.Tk()
        root.withdraw()
        messagebox.showerror(
            "Database Error",
            f"Could not initialize database:\n{e}"
        )
        root.destroy()
