from django.test import TestCase, Client
from django.urls import reverse
from User_Master.models import UserRegister
from Chemist_Master.models import ChemistRegister
from med.models import Medicine


class UserMasterTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = UserRegister.objects.create(
            uid="user@example.com",
            userpwd="password123",
            userfname="John",
            userlname="Doe",
            useraddress="123 Street",
            usercity="City",
            userarea="Area",
            userpincode=123456,
            usercontactno="9876543210"
        )
        self.chemist = ChemistRegister.objects.create(
            cid="chemist@example.com",
            chemistpwd="pass",
            chemistfname="Chemist",
            chemistaddress="Store 1",
            chemistcity="City",
            chemistarea="Area",
            chemistpincode=123456,
            chemistcontactno="9998887770"
        )
        self.medicine = Medicine.objects.create(
            chemist=self.chemist,
            m_name="Paracetamol",
            batch="B123",
            mfg="2023-01-01",
            quantity=100,
            rate=10.0,
            amount=1000.0,
            formulation="Tablet"
        )

    def test_user_creation(self):
        self.assertEqual(self.user.uid, "user@example.com")
        self.assertEqual(str(self.user), "user@example.com")

    def test_signin_valid(self):
        response = self.client.post(reverse('user:signin'), {
            'uid': 'user@example.com',
            'userpwd': 'password123'
        })
        self.assertEqual(response.status_code, 302)
        self.assertEqual(self.client.session.get('user'), 'user@example.com')

    def test_signin_invalid_password(self):
        response = self.client.post(reverse('user:signin'), {
            'uid': 'user@example.com',
            'userpwd': 'wrongpassword'
        })
        self.assertEqual(response.status_code, 200)
        self.assertIn('Invalid password', response.content.decode())

    def test_signup_post(self):
        response = self.client.post(reverse('user:signup'), {
            'uid': 'newuser@example.com',
            'userpwd': 'newpassword',
            'userfname': 'Jane',
            'usermname': 'M',
            'userlname': 'Smith',
            'useraddress': '456 Ave',
            'usercity': 'City',
            'userarea': 'Area',
            'userpincode': 654321,
            'usercontactno': '1234567890'
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(UserRegister.objects.filter(uid='newuser@example.com').exists())

    def test_search_view_authenticated(self):
        session = self.client.session
        session['user'] = self.user.uid
        session.save()

        response = self.client.post(reverse('user:search'), {
            'search': 'Paracetamol'
        })
        self.assertEqual(response.status_code, 200)
        self.assertIn('Paracetamol', response.content.decode())
