class Patient:
    def __init__(self, name, age, gender, address, phone, email,PatientID):
        self.name = name
        self.age = age
        self.gender = gender
        self.address = address
        self.phone = phone 
        self.PatientID = PatientID
        self.email = email
        self.doctor = None
        self.appointment = None

    def setDoctor(self, doctor):
        self.doctor = doctor

    def setAppointment(self, appointment):
        self.appointment = appointment

    def getDoctor(self):
        return self.doctor

    def getAppointment(self):
        return self.appointment 