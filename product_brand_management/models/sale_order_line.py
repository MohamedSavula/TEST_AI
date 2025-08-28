from odoo import fields, models

class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'

    product_brand_id = fields.Many2one(
        'x_product_brand',
        string='Brand',
        related='product_id.product_tmpl_id.product_brand_id',
        store=True,
        readonly=True
    )
    product_brand_line_id = fields.Many2one(
        'x_product_brand_line',
        string='Brand Line',
        related='product_id.product_tmpl_id.product_brand_line_id',
        store=True,
        readonly=True
    )