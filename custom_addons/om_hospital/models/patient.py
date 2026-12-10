from dateutil.relativedelta import relativedelta
from odoo import models, fields, api, _
from odoo.exceptions import ValidationError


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
    age = fields.Integer(
        string='Age',
        compute='_compute_patient_age',
    )
    gender = fields.Selection(
        selection=[('male', 'Male'), ('female', 'Female')],
        string='Patient Gender',
        tracking=True,
    )
    pregnancy_notes = fields.Char(
        string='Pregnancy / OB Notes',
        tracking=True,
    )
    has_emergency_contact = fields.Boolean(
        string='Has Emergency Contact',
        tracking=True,
    )
    emergency_contact = fields.Char(
        string='Emergency Contact',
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

    @api.depends('date_of_birth')
    def _compute_patient_age(self):
        today = fields.Date.today(self)
        for record in self:
            if record.date_of_birth and record.date_of_birth < today:
                record.age = relativedelta(today, record.date_of_birth).years
            else:
                record.age = 0

    @api.ondelete(at_uninstall=False)
    def _check_patient_appointments(self):
        for record in self:
            domain = [('patient_id', '=', record.id)]
            appointments = self.env['hospital.appointment'].search(domain)
            if appointments:
                appointment_references = ', '.join(appointments.mapped('appointment_reference'))
                raise ValidationError(_(
                    f"You cannot delete patient '{record.name}' because active appointments exist:\n{appointment_references}"
                ))
