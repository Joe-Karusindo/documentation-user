# -*- coding: utf-8 -*-

from odoo import fields, models


class StockMove(models.Model):
    _inherit = 'stock.move'

    brand_id = fields.Many2one(
        'product.brand',
        string='Brand',
        related='product_id.product_tmpl_id.brand_id',
    )
    size = fields.Char(
        string='Size',
        related='product_id.product_tmpl_id.size',
    )
    is_pbf = fields.Boolean(
        string='PBF',
        related='product_id.product_tmpl_id.is_pbf',
    )


class StockMoveLine(models.Model):
    _inherit = 'stock.move.line'

    brand_id = fields.Many2one(
        'product.brand',
        string='Brand',
        related='product_id.product_tmpl_id.brand_id',
    )
    size = fields.Char(
        string='Size',
        related='product_id.product_tmpl_id.size',
    )
