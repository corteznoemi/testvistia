# -*- coding: utf-8 -*-

# from odoo import models, fields, api


# class ny_sito_web(models.Model):
#     _name = 'ny_sito_web.ny_sito_web'
#     _description = 'ny_sito_web.ny_sito_web'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

