from odoo import models, fields


class HospitalPatient(models.Model):
    _name = 'hospital.patient'
    _description = 'Hospital Patient'
    _inherit = ['mail.thread']

    name = fields.Char(
        string='Patient Name',
        required=True,
        tracking=True,
    )
    date_of_birth = fields.Date(
        string='Date of Birth (DoB)',
        required=True,
        tracking=True,
    )
    gender = fields.Selection(
        selection=[('male', 'Male'), ('female', 'Female')],
        string='Patient Gender',
        tracking=True,
    )
