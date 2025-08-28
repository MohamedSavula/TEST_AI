from odoo import models, fields

class HelpdeskTicket(models.Model):
    _inherit = 'helpdesk.ticket'

    # This module primarily adds an automated action.
    # The 'state' and 'user_id' fields are expected to be provided by the 'helpdesk' module.
    # No direct field modifications are needed here unless the 'in_progress' state
    # is not available by default, which is unlikely for standard helpdesk module.
    # This file is kept for module structure and potential future extensions.
