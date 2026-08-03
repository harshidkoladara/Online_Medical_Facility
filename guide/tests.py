from django.test import TestCase, Client
from django.urls import reverse
from guide.models import guides


class GuideAppTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.guide_item = guides.objects.create(
            mname="Ibuprofen",
            category="NSAID",
            unit="100mg",
            unit_price=2.5,
            package_unit="10 Tablets",
            package_price=25.0,
            drug="Ibuprofen",
            per_unit="1 Tablet",
            indication="Pain relief",
            contraindication="Ulcers",
            caution="Take after meals",
            side_effect="Nausea"
        )

    def test_guide_creation(self):
        self.assertEqual(self.guide_item.mname, "Ibuprofen")
        self.assertEqual(str(self.guide_item), "Ibuprofen")

    def test_guide_detail_view(self):
        response = self.client.get(reverse('guide:vieww', kwargs={'pk': self.guide_item.pk}))
        self.assertEqual(response.status_code, 200)
        self.assertIn("Ibuprofen", response.content.decode())

    def test_csv_load_view(self):
        response = self.client.get(reverse('guide:csv'))
        self.assertEqual(response.status_code, 200)
