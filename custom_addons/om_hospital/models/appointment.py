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
        ondelete='restrict',
    )
    patient_age = fields.Integer(
        string='Patient Age',
        related='patient_id.age',
    )
    patient_dob = fields.Date(
        string='Patient DOB',
        related='patient_id.date_of_birth',
        store=True,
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
    state = fields.Selection(
        [('draft', 'Draft'), ('rejected', 'Rejected'), ('confirmed', 'Confirmed'), ('ongoing', 'Ongoing'), ('done', 'Done'), ('cancelled', 'Cancelled')],
        default='draft',
        tracking=True,
    )

    @api.model_create_multi
    def create(self, vals_list):
        # print("odoo mates", vals_list)
        for vals in vals_list:
            if not vals.get('appointment_reference') or vals['appointment_reference'] == 'New':
                vals['appointment_reference'] = self.env['ir.sequence'].next_by_code('hospital.appointment') or 'New'
        return super().create(vals_list)

    def _compute_display_name(self):
        for record in self:
            record.display_name = f'[{record.appointment_reference}] - {record.patient_id.name}'

    def action_confirm(self):
        for record in self:
            record.state = 'confirmed'

    def action_reject(self):
        for record in self:
            record.state = 'rejected'

    def action_ongoing(self):
        for record in self:
            record.state = 'ongoing'

    def action_done(self):
        for record in self:
            record.state = 'done'

    def action_cancel(self):
        for record in self:
            record.state = 'cancelled'
