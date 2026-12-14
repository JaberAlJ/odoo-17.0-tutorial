from odoo import models, fields


class PropertyTag(models.Model):
    _name = 'estate.property.tag'
    _description = 'Real Estate Property Tag Model'

    name = fields.Char(string="Property Tag Name", required=True)
    property_ids = fields.Many2many(
        'estate.property',
        string="Properties",
        required=True,
    )
