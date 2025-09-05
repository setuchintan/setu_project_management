from odoo import models, fields


class SetuTaskEntryType(models.Model):
    _name = 'setu.task.entry.type'
    _description = 'Task Entry Type'

    name = fields.Char(string="Name", required=True)
    code = fields.Char(string="Code", required=True)
    track_costing = fields.Boolean(string="Track Costing")
    track_duration = fields.Boolean(string="Track Duration")
