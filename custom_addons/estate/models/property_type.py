from odoo import models, fields


class PropertyType(models.Model):
    _name = 'estate.property.type'
    _description = 'Real Estate Property Type Model'
    _order = 'name'
    _sql_constraints = [
        ('name_unique', 'UNIQUE(name)', 'A property type name must be unique'),
    ]

    name = fields.Char(string="Property Type Name", required=True)
    property_ids = fields.One2many('estate.property', 'property_type_id', string="Property")
