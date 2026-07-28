from Controller.EntryController import EntryController
from Controller.DoctorController import DoctorController
from Controller.PatientController import PatientController
from Controller.AppointmentController import AppointmentController
from Controller.DoctorController import DoctorController
from Controller.PatientController import PatientController
from Controller.AppointmentController import AppointmentController
import sys

#main

def main():
    print("Welcome to Hospital Management System")
    print("Please select an option from the following list")
    print("1. Book an appointment")
    print("2. View patient")
    print("3. View doctor")
    print("4. View appointment")
    print("5. View all patients")
    print("6. View all doctors")
    print("7. View all appointments")
    print("8. Exit")
    option = input("Enter your option: ")
    if option == "1":
        print("Enter doctor ID: ")
        doctorID = input()
        print("Enter patient ID: ")
        patientID = input()
        entryController = EntryController()
        entryController.BookAppointment(doctorID, patientID)
    elif option == "2":
        patientController = PatientController()
        patientID = input("Enter patient ID: ")
        patientController.ViewPatient(patientID)
    elif option == "3":
        doctorController = DoctorController()
        doctorID = input("Enter doctor ID: ")
        doctorController.ViewDoctor(doctorID)
    elif option == "4":
        appointmentController = AppointmentController()
        appointmentID = input("Enter appointment ID: ")
        appointmentController.ViewAppointment(appointmentID)
    elif option == "5":
        patientController = PatientController()
        patientController.ViewAllPatients()
    elif option == "6":
        doctorController = DoctorController()
        doctorController.ViewAllDoctors()
    elif option == "7":
        appointmentController = AppointmentController()
        appointmentController.ViewAllAppointments()
    elif option == "8":
        sys.exit()
    else:
        print("Invalid option")
        main()

if __name__ == "__main__":      
    main()
