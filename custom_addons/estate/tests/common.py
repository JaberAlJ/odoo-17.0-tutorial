from odoo import Command
from odoo.tests.common import TransactionCase


class EstateTestCommon(TransactionCase):
    """Shared setup for the estate module tests, independent of demo data."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()

        cls.property_type = cls.env['estate.property.type'].create({
            'name': 'Estate Test Type',
        })
        cls.property_tag = cls.env['estate.property.tag'].create({
            'name': 'Estate Test Tag',
        })
        cls.buyer = cls.env['res.partner'].create({
            'name': 'Estate Test Buyer',
        })
        cls.property = cls.env['estate.property'].create({
            'name': 'Estate Test Property',
            'expected_price': 100000,
            'property_type_id': cls.property_type.id,
            'property_tag_ids': [Command.set(cls.property_tag.ids)],
        })

    def _create_offer(self, price=90000, property=None):
        return self.env['estate.property.offer'].create({
            'price': price,
            'buyer_id': self.buyer.id,
            'property_id': (property or self.property).id,
        })
