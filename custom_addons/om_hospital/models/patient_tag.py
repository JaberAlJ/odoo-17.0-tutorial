from odoo import models, fields


class PatientTag(models.Model):
    _name = 'patient.tag'
    _description = 'Patient Tag'
    _order = 'sequence,id'

    name = fields.Char(
        string='Patient Tag',
        required=True,
    )
    sequence = fields.Integer(
        string='Sequence',
        default=1,
    )

    def unlink(self):
        return super().unlink()