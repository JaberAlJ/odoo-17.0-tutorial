from jinja2 import defaults
from odoo import models, fields, api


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

    @api.model_create_multi
    def create(self, vals_list):
        # print("odoo mates", vals_list)
        for vals in vals_list:
            if not vals.get('appointment_reference') or vals['appointment_reference'] == 'New':
                vals['appointment_reference'] = self.env['ir.sequence'].next_by_code('hospital.appointment')
        return super().create(vals_list)
