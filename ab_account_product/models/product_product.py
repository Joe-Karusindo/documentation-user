# -*- coding: utf-8 -*-

from lxml import etree

from odoo import api, fields, models


class ProductProduct(models.Model):
    _name = 'product.product'
    _inherit = ['product.product', 'ab.master.data.access.mixin']

    _ab_group_create_unlink = 'ab_account_product.enable_access_master_product_variant'
    _ab_group_write = 'ab_account_product.enable_access_master_product_variant'

    perizinan_bpom = fields.Selection(
        related='product_tmpl_id.perizinan_bpom',
        string='Perizinan BPOM',
        store=True,
        readonly=True,
    )

    @api.model_create_multi
    def create(self, vals_list):
        self._ab_check_access('create')
        return super().create(vals_list)

    def write(self, vals):
        self._ab_check_access('write')
        return super().write(vals)

    def unlink(self):
        self._ab_check_access('unlink')
        return super().unlink()

    @api.model
    def get_view(self, view_id=None, view_type='form', **options):
        res = super().get_view(view_id=view_id, view_type=view_type, **options)
        doc = etree.XML(res['arch'])
        self._ab_apply_view_access(doc, view_type)
        res['arch'] = etree.tostring(doc, encoding='unicode')
        return res
