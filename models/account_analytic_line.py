from odoo import models, fields

class AccountAnalyticLine(models.Model):
    _inherit = 'account.analytic.line'

    entry_type_id = fields.Many2one(
        'setu.task.entry.type',
        string="Entry Type"
    )
    employee_hourly_cost = fields.Float(string="Employee Hourly Cost")
    total_cost = fields.Float(string="Total Cost")