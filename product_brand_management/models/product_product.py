from odoo import fields, models

class ProductProduct(models.Model):
    _inherit = 'product.product'

    brand_id = fields.Many2one(
        'product.brand',
        string='Brand',
        related='product_tmpl_id.brand_id',
        store=True
    )
    brand_line_id = fields.Many2one(
        'product.brand.line',
        string='Brand Line',
        related='product_tmpl_id.brand_line_id',
        store=True
    )