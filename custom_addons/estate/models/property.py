from dateutil.relativedelta import relativedelta
from odoo import models, fields


class Property(models.Model):
    _name = 'estate.property'
    _description = 'Real Estate Property Model'

    name = fields.Char(string="Property Name", required=True)
    description = fields.Text(string="Description")
    postcode = fields.Char(string="Postcode")
    date_availability = fields.Date(
        string="Date Availability",
        default=lambda self: fields.Date.today() + relativedelta(months=3),
        copy=False,
    )
    expected_price = fields.Float(string="Expected Price", required=True)
    selling_price = fields.Float(
        string="Selling Price",
        readonly=True,
        copy=False,
    )
    bedrooms = fields.Integer(
        string="Bedrooms",
        default=2,
    )
    living_area = fields.Integer(string="Living Area")
    facades = fields.Integer(string="Facades")
    garage = fields.Boolean(string="Garage")
    garden = fields.Boolean(string="Garden")
    garden_area = fields.Integer(string="Garden Area")
    garden_orientation = fields.Selection(
        string="Garden Orientation",
        selection=[('north', 'North'), ('south', 'South'), ('east', 'East'), ('west', 'West')],
    )
    state = fields.Selection(
        string="State",
        selection=[('new', 'New'), ('offer received', 'Offer Received'), ('offer accepted', 'Offer Accepted'), ('sold', 'Sold'), ('cancelled', 'Cancelled')],
        required=True,
        copy=False,
        default='new',
    )
    property_type_id = fields.Many2one(
        'estate.property.type',
        string="Property Type",
        required=True,
    )
    buyer_id = fields.Many2one(
        'res.partner',
        string="Buyer",
        required=True,
    )
    salesperson_id = fields.Many2one(
        'res.users',
        string="Sales Person",
        default=lambda self: self.env.user,
        required=True,
    )
    property_tag_ids = fields.Many2many(
        'estate.property.tag',
        string="Property Tags",
        required=True,
    )
    property_offer_ids = fields.One2many(
        'estate.property.offer',
        'property_id',
        string="Property Offers",
    )
    active = fields.Boolean(default=True)
