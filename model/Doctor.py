class Doctor:
    def __init__(self, name, speciality, doctorID):
        self.name = name
        self.speciality = speciality
        self.doctorID = doctorID
        self.patient = None

    def setPatient(self, patient):
        self.patient = patient

    def getPatient(self):
        return self.patient

    def getDoctorID(self):  
        return self.doctorID    

    