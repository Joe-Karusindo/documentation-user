# -*- coding: utf-8 -*-

from odoo import api, fields, models


class AccountMove(models.Model):
    _inherit = 'account.move'

    source_picking_id = fields.Many2one(
        comodel_name='stock.picking',
        string='Source Transfer',
    )
    # Fix: related ke one2many tidak stabil → compute tersimpan
    brand_id = fields.Many2one(
        'product.brand',
        string='Brand Product',
        compute='_compute_brand_id',
        store=True,
    )

    @api.depends('line_ids.brand_id')
    def _compute_brand_id(self):
        for move in self:
            brands = move.line_ids.mapped('brand_id').filtered(lambda b: b)
            move.brand_id = brands[0] if len(brands) == 1 else False

    # Dipertahankan: tombol di view lama mungkin memanggil method ini
    def action_vendor_bill_report(self):
        pass

    def action_credit_note_report(self):
        pass

    def action_customer_credit_note_report(self):
        pass


class AccountMoveLine(models.Model):
    _inherit = 'account.move.line'

    brand_id = fields.Many2one(
        'product.brand',
        string='Brand',
        related='product_id.product_tmpl_id.brand_id',
        store=True,
        readonly=False,
    )

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get('brand_id'):
                if vals.get('statement_line_id'):
                    statement = vals.get('statement_line_id')
                    brand = self.env['account.bank.statement.line'].browse(
                        statement
                    ).brand_id.id
                    vals['brand_id'] = brand
        res = super().create(vals_list)
        for rec in res:
            if rec.statement_line_id and rec.statement_line_id.brand_id:
                rec.brand_id = rec.statement_line_id.brand_id.id
        return res


class AccountReconcileModel(models.Model):
    _inherit = 'account.reconcile.model'

    brand_id = fields.Many2one('product.brand', string='Brand')


class AccountBankStatement(models.Model):
    _inherit = 'account.bank.statement'

    brand_id = fields.Many2one('product.brand', string='Brand')


class AccountBankStatementLine(models.Model):
    _inherit = 'account.bank.statement.line'

    brand_id = fields.Many2one('product.brand', string='Brand')

    def _prepare_reconciliation_move_line(self, move, amount):
        # Dipertahankan seperti modul lama (account_reconcile_oca / API lama)
        res = super()._prepare_reconciliation_move_line(move, amount)
        if self.statement_id.brand_id:
            res['brand_id'] = self.statement_id.brand_id.id
        return res


class AccountJournal(models.Model):
    _inherit = 'account.journal'

    brand_id = fields.Many2one('product.brand', string='Brand')
