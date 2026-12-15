from odoo import models, fields, api
from odoo.tools import date_utils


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

    @api.depends('create_date', 'validity')
    def _compute_date_deadline(self):
        for record in self:
            if record.create_date:
                record.date_deadline = date_utils.add(record.create_date, days=record.validity)
            else:
                record.date_deadline = date_utils.add(fields.Date.today(), days=record.validity)

    def _inverse_date_deadline(self):
        for record in self:
            if record.create_date:
                create_date = record.create_date.date()
            else:
                create_date = fields.Date.today()

            print(create_date)
            record.validity = date_utils.relativedelta(dt1=record.date_deadline, dt2=create_date).days
            print(record.validity)