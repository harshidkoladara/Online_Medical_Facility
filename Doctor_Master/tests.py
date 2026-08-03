from django.test import TestCase, Client
from django.urls import reverse
from Doctor_Master.models import Doctors


class DoctorMasterTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.doctor = Doctors.objects.create(
            did="dr.smith@hospital.com",
            dfname="John",
            dlname="Smith",
            dspecialist="Cardiologist",
            daddress="Heart Clinic",
            dcity="Metropolis",
            darea="Downtown",
            dpincode=110002,
            dcontact="9876543210"
        )

    def test_doctor_creation(self):
        self.assertEqual(self.doctor.did, "dr.smith@hospital.com")
        self.assertIn("Dr. John Smith", str(self.doctor))

    def test_doctor_home_view(self):
        response = self.client.get(reverse('doctor:home'))
        self.assertEqual(response.status_code, 200)
        self.assertIn("John", response.content.decode())
