# -*- coding: utf-8 -*-

from odoo import api, fields, models


class PurchaseRequisition(models.Model):
    _inherit = 'purchase.requisition'

    brand_id = fields.Many2one('product.brand', string='Brand')


class PurchaseRequisitionLine(models.Model):
    _inherit = 'purchase.requisition.line'

    brand_id = fields.Many2one(
        'product.brand',
        string='Brand',
        compute='_compute_brand_id',
        store=True,
        readonly=True,
    )
    grade = fields.Char(
        string='Grade',
        related='product_id.grade',
        readonly=False,
        store=True,
    )
    size = fields.Char(
        string='Size',
        related='product_id.size',
        readonly=False,
        store=True,
    )

    @api.depends('product_id', 'product_id.product_tmpl_id.brand_id')
    def _compute_brand_id(self):
        for rec in self:
            rec.brand_id = rec.product_id.product_tmpl_id.brand_id


class PurchaseOrder(models.Model):
    _inherit = 'purchase.order'

    brand_id = fields.Many2one('product.brand', string='Brand')


class PurchaseOrderLine(models.Model):
    _inherit = 'purchase.order.line'

    brand_id = fields.Many2one(
        'product.brand',
        string='Brand',
        related='product_id.product_tmpl_id.brand_id',
        store=True,
        readonly=True,
    )
    grade = fields.Char(
        string='Grade',
        related='product_id.grade',
        readonly=False,
        store=True,
    )
    size = fields.Char(
        string='Size',
        related='product_id.size',
        readonly=False,
        store=True,
    )
