from odoo import models, fields

class HospitalPatient(models.Model):
    _name = 'hospital.patient'
    _description = 'Hospital Patient'

    name = fields.Char(string='Patient Name', required=True)
    date_of_birth = fields.Date(string='Date of Birth (DoB)', required=True)
    gender = fields.Selection(
        selection=[('male', 'Male'), ('female', 'Female')],
        string='Patient Gender',
    )