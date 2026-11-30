# -*- coding: utf-8 -*-

from lxml import etree

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class ProductTemplate(models.Model):
    _name = 'product.template'
    _inherit = ['product.template', 'ab.master.data.access.mixin']

    _ab_group_create_unlink = 'ab_account_product.enable_access_create_delete_master_product'
    _ab_group_write = 'ab_account_product.enable_access_edit_master_product'

    # --- Farmasi / kimia attributes (perizinan_bpom hanya Selection, tidak dobel) ---
    perizinan_bpom = fields.Selection(
        selection=[
            ('psikotropika', 'Psikotropika'),
            ('prekusor', 'Prekusor'),
            ('oot', 'OOT'),
            ('petalaktam', 'Betalaktam'),
            ('umum', 'Umum'),
        ],
        string='Perizinan BPOM',
    )
    cas = fields.Char(string='CAS')
    e_was = fields.Char(string='E-Was')
    is_eud = fields.Boolean(string='End User Declaration')
    is_pbf = fields.Boolean(string='Product Bahan Farmasi')
    registered = fields.Boolean(
        string='Registered Product',
        readonly=True,
        default=False,
        tracking=True,
    )

    satuan_ukur_id = fields.Many2one('satuan.ukur', string='UOM Coretax')
    kategori_id = fields.Many2one('kategori.product', string='Product Class')
    sub_kategori_id = fields.Many2one(
        'sub.kategori.product',
        string='Product Sub Class',
        domain="[('kategori_id', '=', kategori_id), ('brand_id', '=', brand_id)]",
    )
    group_id = fields.Many2one('group.product', string='Group')
    local_import_id = fields.Many2one('local.import', string='Local/Import')
    size_id = fields.Many2one('size.product', string='Size')
    barang_jasa = fields.Selection(
        selection=[('A', 'A'), ('B', 'B')],
        string='Barang Jasa',
    )

    # Sensible defaults for this deployment (tracking already exists on product.template)
    categ_id = fields.Many2one(
        domain="[('name', '!=', 'by Odoo default')]",
        default=lambda self: self.env['product.category'].search(
            [('name', '=', 'Barang Jadi')], limit=1,
        ),
    )
    detailed_type = fields.Selection(default='product')

    @api.onchange('kategori_id', 'brand_id')
    def _onchange_kategori_brand(self):
        if self.kategori_id and self.brand_id:
            sub = self.env['sub.kategori.product'].search([
                ('kategori_id', '=', self.kategori_id.id),
                ('brand_id', '=', self.brand_id.id),
            ], limit=1)
            self.sub_kategori_id = sub
        else:
            self.sub_kategori_id = False

    @api.model_create_multi
    def create(self, vals_list):
        self._ab_check_access('create')
        records = super().create(vals_list)
        for rec in records:
            if not rec.default_code:
                continue
            duplicate = self.search([
                ('default_code', '=', rec.default_code),
                ('id', '!=', rec.id),
            ], limit=1)
            if duplicate:
                raise ValidationError(_('This Catalog already exists: %s') % rec.default_code)
        return records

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
