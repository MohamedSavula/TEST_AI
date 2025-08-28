from odoo import models, fields, api

class HelpdeskTicket(models.Model):
    _inherit = 'helpdesk.ticket'

    def write(self, vals):
        # Check if user_id is being set or changed
        if 'user_id' in vals and vals['user_id'] and self.user_id != vals['user_id']:
            in_progress_stage = self.env['helpdesk.ticket.stage'].search([('name', '=', 'In Progress')], limit=1)
            if in_progress_stage and self.stage_id != in_progress_stage:
                vals['stage_id'] = in_progress_stage.id
        return super(HelpdeskTicket, self).write(vals)
