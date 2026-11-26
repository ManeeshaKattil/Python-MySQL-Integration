import mysql.connector
from datetime import datetime

class HospitalManagement:
    def __init__(self):
        try:
            self.con = mysql.connector.connect(
                user = 'root',
                password = '123456789',
                host = 'localhost',
                database = 'hospital_management'
            )
            print("Database connected successfully")
        except Exception:
            print("Failed to connect database")

    def register_patient(self, name, age, phone, dept, doctor_name, appointment_date):
        try:
            cursor = self.con.cursor()
            if age <= 0:
                print("Age must be positive")
                return
            data = (name, age, phone, dept, doctor_name, appointment_date,)
            query = 'insert into patients (patient_name, age, phone, department, doctor_name, appointment_date) values (%s, %s, %s, %s, %s, %s)'
            cursor.execute(query, data)
            self.con.commit()
            print("Record added successfully")
            cursor.close()
        except Exception:
            print("Failed to insert record")


    def view_appointments(self, from_date, to_date):
        try:
            cursor = self.con.cursor()
            query = 'select * from patients where appointment_date between %s and %s ORDER by appointment_date'
            data = (from_date, to_date,)
            cursor.execute(query, data)
            records = cursor.fetchall()
            if records:
                for row in records:
                    print(row)
            else:
                print("No records found")
            cursor.close()
        except Exception:
            print("Failed to read records")

    def search_patient(self, p_id, p_name, doc_name):
        try:
            cursor = self.con.cursor()
            pt_name = f"%{p_name}%"
            d_name = f"%{doc_name}%"
            data = (p_id, pt_name, d_name,)
            query = 'select * from patients where patient_id = %s or patient_name like %s or doctor_name like %s;'
            cursor.execute(query, data)
            record = cursor.fetchone()
            if record:
                print(record)
            else:
                print("No record found")
            cursor.close()
        except Exception:
            print("Failed to retrieve record")

    def update_appointment(self, p_id, new_date):
        try:
            cursor = self.con.cursor()
            data = (new_date,p_id,)
            query = 'update patients set appointment_date = %s where patient_id = %s'
            cursor.execute(query, data)
            self.con.commit()
            if cursor.rowcount > 0:
                print(f"{cursor.rowcount} record(s) updated")
            else:
                print("No record found")
            cursor.close()
        except Exception:
            print("Failed to update record")

    def delete_patient(self, p_id):
        try:
            cursor = self.con.cursor()
            data = (p_id,)
            query = 'delete from patients where patient_id = %s'
            cursor.execute(query, data)
            self.con.commit()
            if cursor.rowcount > 0:
                print(f"{cursor.rowcount} record(s) deleted")
            else:
                print("No record found")
            cursor.close()
        except Exception:
            print("Failed to delete record")

    def department_summary(self):
        try:
            cursor = self.con.cursor()
            query = 'select count(*) from patients'
            cursor.execute(query)
            record = cursor.fetchone()
            if record:
                print(f"Total number of patients: {record[0]}")
            else:
                print("No record found")
            cursor.close()

            cursor = self.con.cursor()
            query = 'select avg(age) from patients'
            cursor.execute(query)
            record = cursor.fetchone()
            if record:
                print(f"Average age of all patients: {record[0]}")
            else:
                print("No record found")
            cursor.close()

            cursor = self.con.cursor()
            query = 'select department, count(*) from patients group by department'
            cursor.execute(query)
            records = cursor.fetchall()
            if records:
                for row in records:
                    print(f"Department: {row[0]}   | No. of Patients: {row[1]}")
            else:
                print("No record found")
            cursor.close()
        except Exception:
            print("Failed to print department summary")





p = HospitalManagement()
while(1):
    print("---------------Hospital Management-------------------")
    print("1. Register Patient")
    print("2. View Appointments")
    print("3. Search Patient")
    print("4. Update Appointment Date")
    print("5. Delete Patient Record")
    print("6. Department Summary")
    print("7. Exit")

    ch = int(input("Enter your choice: "))
    if ch == 1:
        name = input("Enter patient name: ")
        age = int(input("Enter patient age: "))
        phone = input("Enter phone number: ")
        dept = input("Enter department: ")
        doctor_name = input("Enter doctor name: ")
        appointment_date = input("Enter appointment date (YYYY-MM-DD): ")
        p.register_patient(name, age, phone, dept, doctor_name, appointment_date)
    elif ch == 2:
        from_date_year = int(input("Enter from date year(yyyy): "))
        from_date_month = int(input("Enter from date month(mm): "))
        from_date_day = int(input("Enter from date day(dd): "))
        from_date = datetime(from_date_year, from_date_month, from_date_day).date()
        to_date_year = int(input("Enter to date year(yyyy): "))
        to_date_month = int(input("Enter to date month(mm): "))
        to_date_day = int(input("Enter to date day(dd): "))
        to_date = datetime(to_date_year, to_date_month, to_date_day).date()
        p.view_appointments(from_date, to_date)
    elif ch == 3:
        p_id = int(input("Enter patient ID to search: "))
        p_name = input("Enter a part of patient name to search: ")
        doc_name = input("Enter a part of doctor name to search: ")
        p.search_patient(p_id, p_name, doc_name)
    elif ch == 4:
        p_id = int(input("Enter patient ID: "))
        new_date = input("Enter new appointment date (YYYY-MM-DD): ")
        p.update_appointment(p_id, new_date)
    elif ch == 5:
        p_id = int(input("Enter patient ID: "))
        p.delete_patient(p_id)
    elif ch == 6:
        p.department_summary()
    elif ch == 7:
        exit()
    else:
        print("Invalid choice!")
