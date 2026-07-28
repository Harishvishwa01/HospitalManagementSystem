class EntryController:

    def BookAppointment(self, doctorID, patientID):
        print("Booking appointment for doctor " + doctorID + " and patient " + patientID)

    def ViewPatient(self, patientID):
        print("Viewing patient " + patientID)

    def ViewDoctor(self, doctorID):
        print("Viewing doctor " + doctorID)

    def ViewAppointment(self, appointmentID):
        print("Viewing appointment " + appointmentID)

    def ViewAllPatients(self):
        print("Viewing all patients")

    def ViewAllDoctors(self):
        print("Viewing all doctors")

    def ViewAllAppointments(self):
        print("Viewing all appointments")


    def greet(self):
        print("Welcome to Hospital Management System")