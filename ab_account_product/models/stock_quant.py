# -*- coding: utf-8 -*-

from lxml import etree

from odoo import fields, models


class StockQuant(models.Model):
    _inherit = 'stock.quant'

    # Dipertahankan: lot_id.expiry_date sesuai modul lama / field custom Anda
    expiry_date = fields.Date(
        related='lot_id.expiry_date',
        string='Expiry Date',
        store=True,
    )
    catalog_no = fields.Char(
        string='Catalog No',
        related='product_id.product_tmpl_id.catalog_no',
        store=True,
    )
    is_eud = fields.Boolean('EUD', related='product_id.is_eud', store=True)
    is_pbf = fields.Boolean('PBF', related='product_id.is_pbf', store=True)
    default_code = fields.Char(
        string='Internal Reference',
        related='product_id.default_code',
    )
    detailed_type = fields.Selection(
        string='Product Type',
        related='product_id.detailed_type',
    )
    categ_id = fields.Many2one(
        comodel_name='product.category',
        string='Product Category',
        related='product_id.categ_id',
    )
    brand_id = fields.Many2one(
        comodel_name='product.brand',
        string='Brand',
        related='product_id.brand_id',
    )

    def get_view(self, view_id=None, view_type='form', **options):
        res = super().get_view(view_id=view_id, view_type=view_type, **options)
        doc = etree.XML(res['arch'])
        if view_type in ('tree', 'form', 'kanban'):
            if not self.user_has_groups(
                'ab_account_product.enable_access_master_inventory_adjustments'
            ):
                for node in doc.xpath('//tree'):
                    node.set('create', 'false')
                    node.set('edit', 'false')
                    node.set('delete', 'false')
                for node in doc.xpath('//form'):
                    node.set('create', 'false')
                    node.set('edit', 'false')
                    node.set('delete', 'false')
                for node in doc.xpath('//kanban'):
                    node.set('create', 'false')
                    node.set('edit', 'false')
                    node.set('delete', 'false')
        res['arch'] = etree.tostring(doc, encoding='unicode')
        return res
