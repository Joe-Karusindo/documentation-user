# -*- coding: utf-8 -*-

from lxml import etree

from odoo import api, fields, models
from odoo.exceptions import ValidationError


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    # Fix: perizinan_bpom hanya Selection (bukan Char + Selection ganda)
    cas = fields.Char(string='CAS')
    is_eud = fields.Boolean('End User Declaration')
    is_pbf = fields.Boolean('Product Bahan Farmasi')
    registered = fields.Boolean(
        'Registered Product',
        readonly=True,
        store=True,
        default=False,
        tracking=True,
    )
    name = fields.Char(
        'Name',
        index='trigram',
        required=True,
        translate=True,
        tracking=True,
    )
    default_code = fields.Char(
        'Internal Reference',
        compute='_compute_default_code',
        inverse='_set_default_code',
        store=True,
        tracking=True,
    )
    list_price = fields.Float(
        'Sales Price',
        default=1.0,
        digits='Product Price',
        help='Price at which the product is sold to customers.',
        tracking=True,
    )
    standard_price = fields.Float(
        'Cost',
        compute='_compute_standard_price',
        inverse='_set_standard_price',
        search='_search_standard_price',
        digits='Product Price',
        groups='base.group_user',
        help="""In Standard Price & AVCO: value of the product (automatically computed in AVCO).
        In FIFO: value of the next unit that will leave the stock (automatically computed).
        Used to value the product when the purchase cost is not known (e.g. inventory adjustment).
        Used to compute margins on sale orders.""",
        tracking=True,
    )
    supplier_taxes_id = fields.Many2many(
        'account.tax',
        'product_supplier_taxes_rel',
        'prod_id',
        'tax_id',
        string='Vendor Taxes',
        help='Default taxes used when buying the product.',
        domain=[('type_tax_use', '=', 'purchase')],
        default=lambda self: self.env.company.account_purchase_tax_id,
        tracking=True,
    )
    purchase_method = fields.Selection(
        [
            ('purchase', 'On ordered quantities'),
            ('receive', 'On received quantities'),
        ],
        string='Control Policy',
        help='On ordered quantities: Control bills based on ordered quantities.\n'
             'On received quantities: Control bills based on received quantities.',
        default='receive',
        tracking=True,
    )
    tracking = fields.Selection(
        [
            ('serial', 'By Unique Serial Number'),
            ('lot', 'By Lots'),
            ('none', 'No Tracking'),
        ],
        string='Tracking',
        required=True,
        default='none',
        compute='_compute_tracking',
        store=True,
        readonly=False,
        precompute=True,
        help='Ensure the traceability of a storable product in your warehouse.',
        tracking=True,
    )
    categ_id = fields.Many2one(
        'product.category',
        'Product Category',
        domain="[('name', '!=', 'by Odoo default')]",
        default=lambda self: self.env['product.category'].search(
            [('name', '=', 'Barang Jadi')], limit=1,
        ),
    )
    detailed_type = fields.Selection(
        [
            ('consu', 'Consumable'),
            ('service', 'Service'),
            ('product', 'Storable Product'),
        ],
        default='product',
        required=True,
    )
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
    e_was = fields.Char(string='E-Was')
    satuan_ukur_id = fields.Many2one('satuan.ukur', string='UOM Coretax')
    kategori_id = fields.Many2one('kategori.product', string='Product Class')
    sub_kategori_id = fields.Many2one(
        'sub.kategori.product',
        string='Product Sub Class',
        domain="[('kategori_id','=',kategori_id), ('brand_id','=',brand_id)]",
    )
    group_id = fields.Many2one('group.product', string='Group')
    local_import_id = fields.Many2one('local.import', string='Local/Import')
    size_id = fields.Many2one('size.product', string='Size')
    barang_jasa = fields.Selection(
        string='Barang Jasa',
        selection=[('A', 'A'), ('B', 'B')],
    )

    @api.onchange('kategori_id', 'brand_id')
    def _onchange_kategori_brand(self):
        if self.kategori_id and self.brand_id:
            sub = self.env['sub.kategori.product'].search([
                ('kategori_id', '=', self.kategori_id.id),
                ('brand_id', '=', self.brand_id.id),
            ], limit=1)
            self.sub_kategori_id = sub.id if sub else False
        else:
            self.sub_kategori_id = False

    @api.model_create_multi
    def create(self, vals_list):
        # Fix: handle create multi dengan benar
        records = super().create(vals_list)
        for rec in records:
            if not rec.default_code:
                continue
            duplicate = self.search([
                ('default_code', '=', rec.default_code),
                ('id', '!=', rec.id),
            ], limit=1)
            if duplicate:
                raise ValidationError('This Catalog already exists!')
        return records

    def get_view(self, view_id=None, view_type='form', **options):
        # Sama seperti modul lama: kunci UI saja (tanpa AccessError server-side)
        res = super().get_view(view_id=view_id, view_type=view_type, **options)
        doc = etree.XML(res['arch'])
        if view_type in ('tree', 'form', 'kanban'):
            if not self.user_has_groups(
                'ab_account_product.enable_access_create_delete_master_product'
            ):
                for node in doc.xpath('//tree'):
                    node.set('create', 'false')
                    node.set('delete', 'false')
                for node in doc.xpath('//form'):
                    node.set('create', 'false')
                    node.set('delete', 'false')
                for node in doc.xpath('//kanban'):
                    node.set('create', 'false')
                    node.set('delete', 'false')
            if not self.user_has_groups(
                'ab_account_product.enable_access_edit_master_product'
            ):
                for node_form in doc.xpath('//form'):
                    node_form.set('edit', 'false')
        res['arch'] = etree.tostring(doc, encoding='unicode')
        return res
