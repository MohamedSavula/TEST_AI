from odoo import models, api, fields

class HelpdeskTicket(models.Model):
    _inherit = 'helpdesk.ticket'

    @api.onchange('user_id')
    def _onchange_user_id_set_in_progress(self):
        if self.user_id:
            # Search for the 'In Progress' stage
            # It's better to use XML ID if available for stability,
            # otherwise search by name.
            # For now, we'll search by name as per the guide.
            in_progress_stage = self.env['helpdesk.stage'].search([('name', '=', 'In Progress')], limit=1)
            if in_progress_stage:
                self.stage_id = in_progress_stage.id
            # else: (Optional) Add logic to handle if the stage is not found
