from django.test import TestCase, Client
from django.urls import reverse
from Chemist_Master.models import ChemistRegister
from med.models import Medicine


class ChemistMasterTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.chemist = ChemistRegister.objects.create(
            cid="chemist@store.com",
            chemistpwd="chemistpass",
            chemistfname="Alex",
            chemistaddress="Main Road",
            chemistcity="Metropolis",
            chemistarea="Central",
            chemistpincode=110001,
            chemistcontactno="9876500000"
        )

    def test_chemist_creation(self):
        self.assertEqual(self.chemist.cid, "chemist@store.com")
        self.assertEqual(str(self.chemist), "chemist@store.com")

    def test_chemist_signin_success(self):
        response = self.client.post(reverse('chemist:ch_signin'), {
            'cid': 'chemist@store.com',
            'chemistpwd': 'chemistpass'
        })
        self.assertEqual(response.status_code, 302)
        self.assertEqual(self.client.session.get('user'), 'chemist@store.com')

    def test_add_medicine(self):
        session = self.client.session
        session['user'] = self.chemist.cid
        session.save()

        response = self.client.post(reverse('chemist:add'), {
            'm_name': 'Amoxicillin',
            'batch': 'B500',
            'mfg': '2023-05-10',
            'qty': '50',
            'rate': '15.5',
            'amount': '775.0',
            'formulation': 'Tablet'
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Medicine.objects.filter(m_name='Amoxicillin').exists())

    def test_uploaded_medi_list(self):
        Medicine.objects.create(
            chemist=self.chemist,
            m_name='Aspirin',
            batch='B1',
            mfg='2023-01-01',
            quantity=20,
            rate=5.0,
            amount=100.0,
            formulation='Tablet'
        )
        session = self.client.session
        session['user'] = self.chemist.cid
        session.save()

        response = self.client.get(reverse('chemist:Uploaded_Medi'))
        self.assertEqual(response.status_code, 200)
        self.assertIn('Aspirin', response.content.decode())
