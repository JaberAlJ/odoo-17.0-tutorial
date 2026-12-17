from odoo import models, fields, api


class PropertyType(models.Model):
    _name = 'estate.property.type'
    _description = 'Real Estate Property Type Model'
    _order = 'name'
    _sql_constraints = [
        ('name_unique', 'UNIQUE(name)', 'A property type name must be unique'),
    ]

    name = fields.Char(string="Property Type Name", required=True)
    property_ids = fields.One2many('estate.property', 'property_type_id', string="Property")
    offer_ids = fields.One2many(
        'estate.property.offer',
        'property_type_id',
        string="Properties Offer",
    )
    offer_count = fields.Integer(string="Number of Offers", compute="_compute_offer_count", store=True)

    @api.depends('offer_ids')
    def _compute_offer_count(self):
        for property_type in self:
            property_type.offer_count = len(property_type.offer_ids)
