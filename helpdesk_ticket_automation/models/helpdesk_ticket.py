from odoo import api, fields, models

class HelpdeskTicket(models.Model):
    _inherit = 'helpdesk.ticket'

    @api.onchange('user_id')
    def _onchange_user_id_set_in_progress_stage(self):
        if self.user_id:
            # Find the 'In Progress' stage by its external ID first (if it's a standard stage)
            in_progress_stage = self.env.ref('helpdesk.stage_in_progress', raise_if_not_found=False)
            if not in_progress_stage:
                # If not found by external ID, search by name
                in_progress_stage = self.env['helpdesk.stage'].search([('name', '=', 'In Progress')], limit=1)
            if not in_progress_stage:
                # If still not found, create it.
                # Assuming 'helpdesk.stage' is the correct model and it has a 'name' field.
                # A default 'sequence' is often good practice.
                in_progress_stage = self.env['helpdesk.stage'].create({'name': 'In Progress', 'sequence': 10})
            if in_progress_stage:
                self.stage_id = in_progress_stage.id