from odoo import fields, models

class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'

    x_brand_id = fields.Many2one(
        'product.brand',
        string='Brand',
        related='product_id.product_tmpl_id.x_brand_id',
        store=True,
        readonly=True
    )
    x_brand_line_id = fields.Many2one(
        'product.brand.line',
        string='Brand Line',
        related='product_id.product_tmpl_id.x_brand_line_id',
        store=True,
        readonly=True
    )