# -*- coding: utf-8 -*-

from lxml import etree

from odoo import api, fields, models


class StockLot(models.Model):
    _inherit = 'stock.lot'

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

    def get_view(self, view_id=None, view_type='form', **options):
        res = super().get_view(view_id=view_id, view_type=view_type, **options)
        doc = etree.XML(res['arch'])
        if view_type in ('tree', 'form', 'kanban'):
            if not self.user_has_groups(
                'ab_account_product.enable_access_edit_delete_master_lot'
            ):
                for node in doc.xpath('//tree'):
                    node.set('create', 'false')
                    node.set('edit', 'false')
                    node.set('delete', 'false')
                for node in doc.xpath('//form'):
                    node.set('create', 'false')
                    node.set('edit', 'false')
                    node.set('delete', 'false')
        res['arch'] = etree.tostring(doc, encoding='unicode')
        return res
