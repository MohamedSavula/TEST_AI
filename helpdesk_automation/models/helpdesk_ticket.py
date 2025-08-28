from odoo import api, fields, models

class HelpdeskTicket(models.Model):
    _inherit = 'helpdesk.ticket'

    @api.onchange('user_id')
    def _onchange_user_id_set_in_progress(self):
        if self.user_id:
            # Search for the 'In Progress' stage
            in_progress_stage = self.env['helpdesk.ticket.stage'].search([('name', '=', 'In Progress')], limit=1)
            if in_progress_stage:
                self.stage_id = in_progress_stage.id
