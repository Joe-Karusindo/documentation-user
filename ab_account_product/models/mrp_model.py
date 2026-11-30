# -*- coding: utf-8 -*-

from odoo import fields, models


class MrpBomLine(models.Model):
    _inherit = 'mrp.bom.line'

    brand_id = fields.Many2one(
        'product.brand',
        string='Brand',
        related='product_id.product_tmpl_id.brand_id',
        store=True,
        readonly=True,
    )
