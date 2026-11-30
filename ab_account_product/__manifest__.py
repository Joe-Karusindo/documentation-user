# -*- coding: utf-8 -*-
{
    'name': 'Account Product',
    'summary': 'Analyze Journal Items by Brand and enrich product master data',
    'description': """
Account Product
===============

* Brand field on Sale, Purchase, Invoice/Bill, Journal Items, Bank Statement, and Reconciliation
* Brand propagation for accounting analysis
* Pharmaceutical/chemical product attributes (BPOM, EUD, PBF, class/subclass, etc.)
* Server-side access control for product, variant, lot, and inventory adjustment masters
    """,
    'author': 'PT. Ismata Nusantara Abadi',
    'website': 'http://www.ismata.co.id',
    'category': 'Accounting',
    'version': '16.0.1.0.0',
    'license': 'LGPL-3',
    # Dependensi dipangkas hanya ke modul yang benar-benar dipakai kode.
    # Tambahkan kembali (mis. stock_landed_costs, ab_purchase_order) jika view
    # kustom Anda membutuhkannya.
    'depends': [
        'base',
        'account',
        'sale',
        'purchase',
        'purchase_requisition',
        'stock',
        'product_expiry',
        'mrp',
        'ab_base',
        'account_reconcile_oca',
    ],
    'data': [
        'security/custom_group_user.xml',
        'security/ir.model.access.csv',
        'views/product_model_views.xml',
        'views/product_template_views.xml',
        'views/account_views.xml',
        'views/sale_views.xml',
        'views/purchase_views.xml',
        'views/stock_views.xml',
        'views/stock_quant_views.xml',
        'views/mrp_views.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}
