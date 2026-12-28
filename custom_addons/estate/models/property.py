from dateutil.relativedelta import relativedelta
from odoo import models, fields, api
from odoo.exceptions import ValidationError
from odoo.tools import date_utils
from odoo.tools.float_utils import float_compare, float_is_zero


class Property(models.Model):
    _name = 'estate.property'
    _description = 'Real Estate Property Model'
    _order = 'id desc'
    _sql_constraints = [
        ('check_expected_price', 'CHECK (expected_price > 0)', 'A property expected price must be strictly positive'),
        ('check_selling_price', 'CHECK (selling_price > 0)', 'A property selling price must be positive'),
    ]

    name = fields.Char(string="Property Name", required=True)
    description = fields.Text(string="Description")
    postcode = fields.Char(string="Postcode")
    date_availability = fields.Date(
        string="Date Availability",
        default=lambda self: fields.Date.today() + relativedelta(months=3),
        # default=lambda self: date_utils.add(fields.Date.today(), months=3),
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
        selection=[('new', 'New'), ('offer received', 'Offer Received'), ('offer accepted', 'Offer Accepted'),
                   ('sold', 'Sold'), ('cancelled', 'Cancelled')],
        required=True,
        copy=False,
        default='new',
    )
    property_type_id = fields.Many2one(
        'estate.property.type',
        string="Property Type",
        required=True,
        ondelete='restrict',
    )
    buyer_id = fields.Many2one(
        'res.partner',
        string="Buyer",
    )
    salesperson_id = fields.Many2one(
        'res.users',
        string="Sales Person",
        default=lambda self: self.env.user,
        required=True,
    )
    company_id = fields.Many2one(
        string="Company",
        comodel_name='res.company',
        required=True,
        default=lambda self: self.env.company.id,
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
    total_area = fields.Float(string="Total Area", compute="_compute_total_area", readonly=True, store=True)
    best_price = fields.Float(string="Best Offer Price", compute="_compute_best_price", readonly=True, store=True)

    @api.depends('living_area', 'garden_area')
    def _compute_total_area(self):
        for record in self:
            record.total_area = record.living_area + record.garden_area

    @api.depends('property_offer_ids.price')
    def _compute_best_price(self):
        for record in self:
            record.best_price = max(record.property_offer_ids.mapped('price'), default=0.0)

    @api.onchange('garden')
    def _onchange_garden(self):
        if self.garden:
            self.garden_area = 10
            self.garden_orientation = 'north'
        else:
            self.garden_area = 0
            self.garden_orientation = False

    def action_set_sold(self):
        for record in self:
            if record.state == 'cancelled':
                raise ValidationError('You cannot sell a cancelled property.')
            if not record.property_offer_ids.filtered(lambda offer: offer.status == 'accepted'):
                raise ValidationError('You cannot sell a property with no accepted offers.')
            record.state = 'sold'

        return True

    def action_set_cancelled(self):
        for record in self:
            if record.state == 'sold':
                raise ValidationError('You cannot cancel a sold property.')
            record.state = 'cancelled'

        return True

    @api.constrains('selling_price', 'expected_price')
    def _check_prices(self):
        for record in self:
            if float_is_zero(record.selling_price, precision_digits=2):
                continue

            if float_compare(
                    record.selling_price,
                    record.expected_price * 0.9,
                    precision_digits=2,
            ) < 0:
                raise ValidationError(
                    "The selling price must be at less 90% of the expected price! You must reduce the expected price if you want to accept this offer"
                )

    def write(self, vals):
        if "expected_price" in vals:
            for record in self:
                if not float_is_zero(record.selling_price, precision_digits=2):
                    if float_compare(
                            vals["expected_price"], record.expected_price, precision_digits=2
                    ) != 0:
                        raise ValidationError(
                            "You cannot change the expected price once a selling price is set."
                        )
        return super().write(vals)

    @api.ondelete(at_uninstall=False)
    def _unlink_if_not_new_or_cancelled(self):
        for record in self:
            if record.state not in ('new', 'cancelled'):
                raise ValidationError(
                    "You can only delete properties that are New or Canceled."
                )
