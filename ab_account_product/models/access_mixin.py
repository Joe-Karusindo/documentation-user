# -*- coding: utf-8 -*-

from odoo import _, models
from odoo.exceptions import AccessError


class AbMasterDataAccessMixin(models.AbstractModel):
    """Server-side + UI access helpers for master-data lockdown.

    ir.model.access alone cannot revoke create/write rights already granted by
    stock/product ACL. This mixin enforces optional group checks on create,
    write, and unlink, and mirrors the same rules in get_view for the UI.
    """

    _name = 'ab.master.data.access.mixin'
    _description = 'Master Data Access Mixin'

    # Override per model with XML IDs of security groups (or False to skip).
    _ab_group_create_unlink = False
    _ab_group_write = False

    def _ab_check_access(self, operation):
        if self.env.su:
            return
        if operation in ('create', 'unlink'):
            group = self._ab_group_create_unlink
            if group and not self.user_has_groups(group):
                raise AccessError(_(
                    'You are not allowed to %s records on %s.'
                ) % (operation, self._description or self._name))
        elif operation == 'write':
            group = self._ab_group_write or self._ab_group_create_unlink
            if group and not self.user_has_groups(group):
                raise AccessError(_(
                    'You are not allowed to edit records on %s.'
                ) % (self._description or self._name))

    def _ab_apply_view_access(self, doc, view_type):
        """Disable create/edit/delete on tree/form/kanban when group missing."""
        if view_type not in ('tree', 'form', 'kanban'):
            return doc

        can_create_unlink = (
            not self._ab_group_create_unlink
            or self.user_has_groups(self._ab_group_create_unlink)
        )
        write_group = self._ab_group_write or self._ab_group_create_unlink
        can_write = (
            not write_group
            or self.user_has_groups(write_group)
        )

        for tag in ('tree', 'form', 'kanban'):
            for node in doc.xpath('//%s' % tag):
                if not can_create_unlink:
                    node.set('create', 'false')
                    node.set('delete', 'false')
                if not can_write:
                    node.set('edit', 'false')
        return doc
