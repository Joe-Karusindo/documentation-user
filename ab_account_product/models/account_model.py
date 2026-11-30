# -*- coding: utf-8 -*-

from odoo import api, fields, models


class AccountMove(models.Model):
    _inherit = 'account.move'

    source_picking_id = fields.Many2one(
        comodel_name='stock.picking',
        string='Source Transfer',
        copy=False,
    )
    # Fixed: related ke one2many tidak konsisten.
    # Brand di-set hanya jika semua line ber-brand punya brand yang sama.
    brand_id = fields.Many2one(
        'product.brand',
        string='Brand Product',
        compute='_compute_brand_id',
        store=True,
        index=True,
    )

    @api.depends('line_ids.brand_id')
    def _compute_brand_id(self):
        for move in self:
            brands = move.line_ids.mapped('brand_id').filtered(lambda b: b)
            move.brand_id = brands[0] if len(brands) == 1 else False


class AccountMoveLine(models.Model):
    _inherit = 'account.move.line'

    # Stored biasa (bukan related-only) agar brand dari bank statement
    # tanpa product tidak tertimpa False.
    brand_id = fields.Many2one(
        'product.brand',
        string='Brand',
        index=True,
    )

    def _ab_resolve_brand_id(self, vals):
        if vals.get('brand_id'):
            return vals['brand_id']
        product_id = vals.get('product_id')
        if product_id:
            product = self.env['product.product'].browse(product_id)
            if product.product_tmpl_id.brand_id:
                return product.product_tmpl_id.brand_id.id
        statement_line_id = vals.get('statement_line_id')
        if statement_line_id:
            statement_line = self.env['account.bank.statement.line'].browse(statement_line_id)
            if statement_line.brand_id:
                return statement_line.brand_id.id
            if statement_line.statement_id.brand_id:
                return statement_line.statement_id.brand_id.id
        return False

    @api.onchange('product_id')
    def _onchange_product_id_brand(self):
        for line in self:
            if line.product_id and line.product_id.product_tmpl_id.brand_id:
                line.brand_id = line.product_id.product_tmpl_id.brand_id

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            brand_id = self._ab_resolve_brand_id(vals)
            if brand_id:
                vals['brand_id'] = brand_id
        return super().create(vals_list)

    def write(self, vals):
        res = super().write(vals)
        if 'product_id' in vals and 'brand_id' not in vals:
            for line in self:
                brand = line.product_id.product_tmpl_id.brand_id
                if brand and line.brand_id != brand:
                    super(AccountMoveLine, line).write({'brand_id': brand.id})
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

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('brand_id'):
                continue
            statement_id = vals.get('statement_id')
            if statement_id:
                statement = self.env['account.bank.statement'].browse(statement_id)
                if statement.brand_id:
                    vals['brand_id'] = statement.brand_id.id
        return super().create(vals_list)

    def _prepare_move_line_default_vals(self, counterpart_account_id=None):
        """Odoo 16 API (menggantikan _prepare_reconciliation_move_line)."""
        vals_list = super()._prepare_move_line_default_vals(
            counterpart_account_id=counterpart_account_id,
        )
        brand = self.brand_id or self.statement_id.brand_id
        if brand:
            for vals in vals_list:
                vals.setdefault('brand_id', brand.id)
        return vals_list


class AccountJournal(models.Model):
    _inherit = 'account.journal'

    brand_id = fields.Many2one('product.brand', string='Brand')
