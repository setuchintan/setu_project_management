from odoo import models, fields


class SetuTaskType(models.Model):
    _name = 'setu.task.type'
    _description = 'Task Type'

    name = fields.Char(string="Name", required=True)
    track_costing = fields.Boolean(string="Track Costing")
    track_duration = fields.Boolean(string="Track Duration")
    is_overhead = fields.Boolean(string="Is Over Head?")
