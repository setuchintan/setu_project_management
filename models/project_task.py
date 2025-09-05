from odoo import models, fields

class ProjectTask(models.Model):
    _inherit = 'project.task'

    allocated_hours = fields.Float(string="Allocated Hours")
    task_duration = fields.Float(string="Task Duration")
    timesheet_duration = fields.Float(string="Timesheet Duration")
    estimated_cost = fields.Float(string="Estimated Cost")
    actual_cost = fields.Float(string="Actual Cost")
    roi_value = fields.Float(string="ROI in Value")
    roi_percent = fields.Float(string="ROI %")
    track_duration = fields.Boolean(string="Track Duration")
    track_costing = fields.Boolean(string="Track Costing")
