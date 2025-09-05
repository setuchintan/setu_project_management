from odoo import models, fields

class ProjectProject(models.Model):
    _inherit = 'project.project'

    track_costing = fields.Boolean(string="Track Costing")
    track_duration = fields.Boolean(string="Track Duration")
    total_duration = fields.Float(string="Total Duration")
    estimated_cost = fields.Float(string="Estimated Cost")
    actual_cost = fields.Float(string="Actual Cost")
    overhead_cost = fields.Float(string="Over Head Cost")
    total_cost = fields.Float(string="Total Cost")
    roi_value = fields.Float(string="ROI In Value")
    roi_percent = fields.Float(string="ROI %")
