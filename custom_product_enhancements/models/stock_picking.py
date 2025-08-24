from odoo import fields, models

class StockPicking(models.Model):
    _inherit = 'stock.picking'

    x_awb_reference_number = fields.Char(string='AWB Reference Number')
    x_shopify_status = fields.Char(string='Shopify Status')
    x_shipping_cost = fields.Float(string='Shipping Cost')
    x_representative_id = fields.Many2one('res.users', string='Sales Representative')

    def _get_sale_order_representative(self):
        self.ensure_one()
        if self.origin:
            sale_order = self.env['sale.order'].search([('name', '=', self.origin)], limit=1)
            if sale_order and sale_order.user_id:
                return sale_order.user_id.id
        return False

    def _compute_representative_id(self):
        for picking in self:
            picking.x_representative_id = picking._get_sale_order_representative()

    # This compute method will be called when the record is created or updated
    # However, for initial population from sale.order, it's better to override create/write
    # or use a default value that calls the _get_sale_order_representative method.
    # For simplicity and directness, we'll rely on overriding create/write if needed,
    # or a server action/automated action for existing records.
    # For new records created from sale.order, the default value approach is more robust.

    # Override create method to set x_representative_id from sale.order
    @classmethod
    def create(cls, vals):
        record = super().create(vals)
        if record.origin and not record.x_representative_id:
            sale_order = record.env['sale.order'].search([('name', '=', record.origin)], limit=1)
            if sale_order and sale_order.user_id:
                record.x_representative_id = sale_order.user_id.id
        return record
