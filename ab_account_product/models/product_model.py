# -*- coding: utf-8 -*-

from odoo import fields, models


class SatuanUkur(models.Model):
    _name = 'satuan.ukur'
    _description = 'Satuan Ukur'

    name = fields.Char(string='Name', required=True)


class KategoriProduct(models.Model):
    _name = 'kategori.product'
    _description = 'Kategori Product'

    name = fields.Char(string='Name', required=True)
    brand_id = fields.Many2one('product.brand', string='Brand')
    sub_kategori_ids = fields.One2many(
        'sub.kategori.product',
        'kategori_id',
        string='Product Sub Class',
    )


class SubKategoriProduct(models.Model):
    _name = 'sub.kategori.product'
    _description = 'Product Sub Class'

    name = fields.Char(string='Name', required=True)
    kategori_id = fields.Many2one(
        'kategori.product',
        string='Product Class',
        ondelete='cascade',
    )
    brand_id = fields.Many2one('product.brand', string='Brand')


class GroupProduct(models.Model):
    _name = 'group.product'
    _description = 'Group Product'

    name = fields.Char(string='Name', required=True)


class LocalImport(models.Model):
    _name = 'local.import'
    _description = 'Local/Import'

    name = fields.Char(string='Name', required=True)


class SizeProduct(models.Model):
    """Fixed: previously duplicated class name LocalImport with _name size.product."""

    _name = 'size.product'
    _description = 'Size Product'

    name = fields.Char(string='Name', required=True)
