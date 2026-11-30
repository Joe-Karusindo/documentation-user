# -*- coding: utf-8 -*-

from lxml import etree

from odoo import api, fields, models


class StockLot(models.Model):
    _name = 'stock.lot'
    _inherit = ['stock.lot', 'ab.master.data.access.mixin']

    # Hanya kunci UI master lot. Create lot saat receiving tetap diizinkan
    # lewat stock.move (jangan override create/write/unlink).
    _ab_group_create_unlink = 'ab_account_product.enable_access_edit_delete_master_lot'
    _ab_group_write = 'ab_account_product.enable_access_edit_delete_master_lot'

    brand_id = fields.Many2one(
        related='product_id.brand_id',
        string='Brand',
        readonly=True,
        store=True,
    )
    ref = fields.Char(
        string='Internal Reference',
        compute='_compute_ref_from_product',
        store=True,
        readonly=False,
    )

    @api.depends('product_id', 'product_id.default_code')
    def _compute_ref_from_product(self):
        for lot in self:
            lot.ref = lot.product_id.default_code or False

    @api.model
    def get_view(self, view_id=None, view_type='form', **options):
        res = super().get_view(view_id=view_id, view_type=view_type, **options)
        doc = etree.XML(res['arch'])
        self._ab_apply_view_access(doc, view_type)
        res['arch'] = etree.tostring(doc, encoding='unicode')
        return res
