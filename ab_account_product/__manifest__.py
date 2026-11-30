# -*- coding: utf-8 -*-
{
    'name': "Account Product",

    'summary': """
        Analyze Journal Items by Brand
    """,

    'description': """
        * New Brand field in Sale, Purchase, Invoice, and Bill
        * New Brand field in Journal Items to Analyze the Created Moves
        * New Brand field for Reconciliation
    """,

    'author': "PT. Ismata Nusantara Abadi",
    'website': "http://www.ismata.co.id",

    'category': 'Uncategorized',
    'version': '16.0.0.1.2',

    # Dependensi dikembalikan sama seperti modul lama yang sudah stabil.
    'depends': [
        'base',
        'account',
        'stock',
        'ab_base',
        'ab_stock_picking',
        'om_account_accountant',
        'om_account_asset',
        'account_reconcile_oca',
        'ab_product_harmonized_system_v16',
        'ab_purchase_order',
        'mrp',
        'stock_landed_costs',
        'mrp_landed_costs',
        'purchase_price_diff',
    ],

    'data': [
        'security/ir.model.access.csv',
        'security/custom_group_user.xml',
        'views/account_views.xml',
        'views/stock_quant_views.xml',
        'views/sale_views.xml',
        'views/purchase_views.xml',
        'views/stock_views.xml',
        'views/mrp_views.xml',
        'views/product_template_views.xml',
        'views/product_model_views.xml',
        'views/templates.xml',
    ],
    'demo': [
        'demo/demo.xml',
    ],
    'auto_install': False,
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
