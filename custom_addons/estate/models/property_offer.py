from odoo import models, fields


class PropertyOffer(models.Model):
    _name = 'estate.property.offer'
    _description = 'Real Estate Property Offer Model'

    price = fields.Float(
        string="Price",
    )
    status = fields.Selection(
        string="Status",
        selection=[('accepted', 'Accepted'), ('refused', 'Rejected')],
        copy=False,
    )
    buyer_id = fields.Many2one(
        comodel_name='res.partner',
        string="Buyer",
        required=True,
    )
    property_id = fields.Many2one(
        comodel_name='estate.property',
        string="Property",
        required=True,
    )
