from django.test import TestCase, Client
from django.urls import reverse
from Chemist_Master.models import ChemistRegister
from med.models import Medicine


class MedAppTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.chemist = ChemistRegister.objects.create(
            cid="medchemist@store.com",
            chemistpwd="password",
            chemistfname="Store",
            chemistaddress="Street 5",
            chemistcity="Metropolis",
            chemistarea="North",
            chemistpincode=110003,
            chemistcontactno="9876543211"
        )
        self.med = Medicine.objects.create(
            chemist=self.chemist,
            m_name="Cetirizine",
            batch="CT01",
            mfg="2023-02-01",
            quantity=50,
            rate=4.0,
            amount=200.0,
            formulation="Tablet"
        )

    def test_medicine_string(self):
        self.assertEqual(str(self.med), "Cetirizine")

    def test_show_view(self):
        response = self.client.get(reverse('med:show'))
        self.assertEqual(response.status_code, 200)
        self.assertIn("Cetirizine", response.content.decode())

    def test_profilesearch_view(self):
        response = self.client.get(reverse('med:profilesearch', kwargs={'para': 'Cetirizine'}))
        self.assertEqual(response.status_code, 200)
        self.assertIn("Cetirizine", response.content.decode())
