# -*- coding: utf-8 -*-
from odoo import models, fields


class SetuProjectStatusConfiguration(models.Model):
    _name = 'setu.project.status.configuration'
    _description = 'Project Status Configuration'

    name = fields.Char(string="Name", required=True)
    start_from = fields.Float(string="Start")
    end = fields.Float(string="End")
