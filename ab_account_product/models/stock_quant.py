# -*- coding: utf-8 -*-

from lxml import etree

from odoo import api, fields, models


class StockQuant(models.Model):
    _name = 'stock.quant'
    _inherit = ['stock.quant', 'ab.master.data.access.mixin']

    # Hanya kunci UI inventory adjustment. Jangan override create/write/unlink:
    # stock.quant dibuat/diubah otomatis oleh stock.move.
    _ab_group_create_unlink = 'ab_account_product.enable_access_master_inventory_adjustments'
    _ab_group_write = 'ab_account_product.enable_access_master_inventory_adjustments'

    expiry_date = fields.Date(
        related='lot_id.expiration_date',
        string='Expiry Date',
        store=True,
        readonly=True,
    )
    catalog_no = fields.Char(
        string='Catalog No',
        related='product_id.product_tmpl_id.catalog_no',
        store=True,
        readonly=True,
    )
    is_eud = fields.Boolean(
        string='EUD',
        related='product_id.product_tmpl_id.is_eud',
        store=True,
        readonly=True,
    )
    is_pbf = fields.Boolean(
        string='PBF',
        related='product_id.product_tmpl_id.is_pbf',
        store=True,
        readonly=True,
    )
    default_code = fields.Char(
        string='Internal Reference',
        related='product_id.default_code',
        readonly=True,
    )
    detailed_type = fields.Selection(
        string='Product Type',
        related='product_id.detailed_type',
        readonly=True,
    )
    categ_id = fields.Many2one(
        related='product_id.categ_id',
        string='Product Category',
        readonly=True,
    )
    brand_id = fields.Many2one(
        related='product_id.brand_id',
        string='Brand',
        readonly=True,
    )

    @api.model
    def get_view(self, view_id=None, view_type='form', **options):
        res = super().get_view(view_id=view_id, view_type=view_type, **options)
        doc = etree.XML(res['arch'])
        self._ab_apply_view_access(doc, view_type)
        res['arch'] = etree.tostring(doc, encoding='unicode')
        return res
