from jinja2 import defaults
from odoo import models, fields


class HospitalAppointment(models.Model):
    _name = 'hospital.appointment'
    _description = 'Hospital Appointment'
    _inherit = ['mail.thread']
    _rec_name = 'patient_id'

    appointment_reference = fields.Char(
        string='Appointment Reference',
        default='New'
    )
    patient_id = fields.Many2one(
        "hospital.patient",
        string='Patient',
        required=True,
        tracking=True,
    )
    appointment_date = fields.Date(
        string='Appointment Date',
        required=True,
        tracking=True,
    )
    note = fields.Text(
        string='Note',
        tracking=True,
    )
