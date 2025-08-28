from odoo import fields, models

class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'

    brand_id = fields.Many2one(
        'product.brand',
        string='Brand',
        related='product_id.brand_id',
        store=True,
        readonly=True
    )
    brand_line_id = fields.Many2one(
        'product.brand.line',
        string='Brand Line',
        related='product_id.brand_line_id',
        store=True,
        readonly=True
    )