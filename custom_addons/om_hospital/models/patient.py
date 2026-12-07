from odoo import models, fields


class HospitalPatient(models.Model):
    _name = 'hospital.patient'
    _description = 'Hospital Patient'
    _inherit = ['mail.thread']
    _rec_names_search = ['id']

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
    tag_ids = fields.Many2many(
        'patient.tag',
        'patient_tag_rel',
        'patient_id',
        'patient_tag_id',
        string='Tags',
        tracking=True,
    )
    appointment_ids = fields.One2many(
        comodel_name='hospital.appointment',
        inverse_name='patient_id',
        string='Appointments',
    )
