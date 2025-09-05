# -*- coding: utf-8 -*-
from odoo import models, fields


class ProjectProjectStage(models.Model):
    _inherit = 'project.project.stage'

    track_duration = fields.Boolean(string="Track Duration")
    allow_timesheet_entry = fields.Boolean(string="Allow Timesheet Entry")
