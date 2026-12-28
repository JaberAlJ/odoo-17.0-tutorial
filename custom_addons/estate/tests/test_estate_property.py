from odoo.exceptions import UserError
from odoo.tests import tagged

from .common import EstateTestCommon


@tagged('post_install', '-at_install')
class TestEstateProperty(EstateTestCommon):

    def test_cannot_sell_property_without_accepted_offer(self):
        """Selling a property is forbidden until an offer is accepted."""
        with self.assertRaises(UserError):
            self.property.action_set_sold()
        self.assertEqual(self.property.state, 'new')

        # An existing offer that has not been accepted is not enough.
        self._create_offer()
        with self.assertRaises(UserError):
            self.property.action_set_sold()
        self.assertEqual(self.property.state, 'offer received')

    def test_action_set_sold_with_accepted_offer(self):
        """A property with an accepted offer is marked as sold."""
        offer = self._create_offer()
        offer.action_set_accepted()

        self.property.action_set_sold()
        self.assertRecordValues(self.property, [
            {'state': 'sold', 'buyer_id': self.buyer.id, 'selling_price': offer.price},
        ])

    def test_cannot_create_offer_for_sold_property(self):
        """No offer can be created once the property is sold."""
        offer = self._create_offer()
        offer.action_set_accepted()
        self.property.action_set_sold()

        with self.assertRaises(UserError):
            self._create_offer(price=100000)
        self.assertEqual(len(self.property.property_offer_ids), 1)
