from odoo import models, fields
from random import randint


class PropertyTag(models.Model):
    _name = 'estate.property.tag'
    _description = 'Real Estate Property Tag Model'
    _order = 'name'
    _sql_constraints = [
        ('name_unique', 'UNIQUE(name)', 'A property tag name must be unique'),
    ]

    @staticmethod
    def _default_color():
        return randint(1, 11)

    name = fields.Char(string="Property Tag Name", required=True)
    property_ids = fields.Many2many(
        'estate.property',
        string="Properties",
        required=True,
    )
    sequence = fields.Integer(string="Sequence", default=1, help="Used to determine the order of the property tags")
    color = fields.Integer(
        string="Color",
        default=lambda self: self._default_color(),
        help="Used to determine the color of the property tags"
    )
