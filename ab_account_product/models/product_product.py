# -*- coding: utf-8 -*-

from lxml import etree

from odoo import fields, models


class ProductProduct(models.Model):
    _inherit = 'product.product'

    perizinan_bpom = fields.Selection(
        string='Perizinan BPOM',
        selection=[
            ('psikotropika', 'Psikotropika'),
            ('prekusor', 'Prekusor'),
            ('oot', 'OOT'),
            ('petalaktam', 'Betalaktam'),
            ('umum', 'Umum'),
        ],
        related='product_tmpl_id.perizinan_bpom',
        store=True,
    )

    def get_view(self, view_id=None, view_type='form', **options):
        res = super().get_view(view_id=view_id, view_type=view_type, **options)
        doc = etree.XML(res['arch'])
        if view_type in ('tree', 'form', 'kanban'):
            if not self.user_has_groups(
                'ab_account_product.enable_access_master_product_variant'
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
