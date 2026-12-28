from odoo.tests import tagged
from odoo.tests.common import Form

from .common import EstateTestCommon


@tagged('post_install', '-at_install')
class TestEstatePropertyForm(EstateTestCommon):

    def test_garden_onchange_on_create(self):
        """Checking and unchecking Garden in the form sets and resets its details."""
        with Form(self.env['estate.property']) as property_form:
            property_form.name = 'Garden Form Property'
            property_form.expected_price = 100000
            property_form.property_type_id = self.property_type
            property_form.property_tag_ids.add(self.property_tag)

            property_form.garden = True
            self.assertEqual(property_form.garden_area, 10)
            self.assertEqual(property_form.garden_orientation, 'north')

            property_form.garden = False
            self.assertEqual(property_form.garden_area, 0)
            self.assertFalse(property_form.garden_orientation)

        self.assertRecordValues(property_form.record, [
            {'garden': False, 'garden_area': 0, 'garden_orientation': False},
        ])

    def test_garden_onchange_on_edit(self):
        """Unchecking Garden on an existing property resets its area and orientation."""
        self.property.write({
            'garden': True,
            'garden_area': 50,
            'garden_orientation': 'south',
        })

        with Form(self.property) as property_form:
            property_form.garden = False
            self.assertEqual(property_form.garden_area, 0)
            self.assertFalse(property_form.garden_orientation)

        self.assertRecordValues(self.property, [
            {'garden': False, 'garden_area': 0, 'garden_orientation': False},
        ])
