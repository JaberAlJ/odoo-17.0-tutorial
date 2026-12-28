from odoo import models, fields, api
from odoo.exceptions import ValidationError
from odoo.tools import date_utils
from odoo.tools.float_utils import float_compare


class PropertyOffer(models.Model):
    _name = 'estate.property.offer'
    _description = 'Real Estate Property Offer Model'
    _order = 'price desc'
    _sql_constraints = [
        ('check_price', 'CHECK (price > 0)', 'An offer price must be strictly positive'),
    ]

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
    validity = fields.Integer(
        string="Validity",
        default=7,
    )
    date_deadline = fields.Date(
        string="Date of Deadline",
        compute='_compute_date_deadline',
        inverse='_inverse_date_deadline',
        store=True,
    )
    property_type_id = fields.Many2one(
        comodel_name='estate.property.type',
        string="Property Type",
        related='property_id.property_type_id',
        store=True,
    )

    BLOCKED_PROPERTY_STATES = ('offer accepted', 'sold', 'cancelled')

    @api.depends('create_date', 'validity')
    def _compute_date_deadline(self):
        for record in self:
            if record.create_date:
                record.date_deadline = date_utils.add(record.create_date, days=record.validity)
            else:
                record.date_deadline = date_utils.add(fields.Date.today(), days=record.validity)

    @api.onchange('date_deadline')
    def _inverse_date_deadline(self):
        for record in self:
            if record.create_date:
                create_date = record.create_date.date()
            else:
                create_date = fields.Date.today()

            record.validity = date_utils.relativedelta(dt1=record.date_deadline, dt2=create_date).days

    @api.model_create_multi
    def create(self, vals_list):
        highest_prices = {}
        for vals in vals_list:
            property_id = vals.get('property_id')
            if not property_id:
                continue

            property = self.env['estate.property'].browse(property_id)
            if property.state == 'sold':
                raise ValidationError("You cannot create an offer for a sold property.")

            if 'price' not in vals:
                continue

            if property_id not in highest_prices:
                highest_prices[property_id] = max(
                    property.property_offer_ids.mapped('price'),
                    default=None,
                )

            highest_price = highest_prices[property_id]
            if highest_price is not None and float_compare(
                    vals['price'], highest_price, precision_digits=2
            ) < 0:
                raise ValidationError(
                    "An offer cannot be lower than an existing offer."
                )

            if highest_price is None or float_compare(
                    vals['price'], highest_price, precision_digits=2
            ) > 0:
                highest_prices[property_id] = vals['price']

        offers = super().create(vals_list)

        for offer in offers:
            if offer.property_id.state == 'new':
                offer.property_id.state = 'offer received'

        return offers

    def _check_property_state(self, record):
        if record.property_id.state in self.BLOCKED_PROPERTY_STATES:
            raise ValidationError(
                "You cannot accept or reject an offer when the property is "
                "'Offer Accepted', 'Sold', or 'Cancelled'."
            )

    def action_set_accepted(self):
        for record in self:
            self._check_property_state(record)

            accepted_offer = self.search([
                ('property_id', '=', record.property_id.id),
                ('status', '=', 'accepted'),
                ('id', '!=', record.id),
            ], limit=1)

            if accepted_offer:
                raise ValidationError(
                    "An offer has already been accepted for this property!"
                )

            record.status = 'accepted'
            record.property_id.write({
                'state': 'offer accepted',
                'buyer_id': record.buyer_id.id,
                'selling_price': record.price,
            })
        return True

    def action_set_refused(self):
        for record in self:
            self._check_property_state(record)

            record.status = 'refused'
        return True

    # This computed method was replaced with the filed attribute 'related'
    @api.depends('property_id')
    def _compute_property_type_id(self):
        for record in self:
            record.property_type_id = record.property_id.property_type_id.id
