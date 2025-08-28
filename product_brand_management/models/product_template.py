from odoo import fields, models

class ProductTemplate(models.Model):
    _inherit = 'product.template'

    brand_id = fields.Many2one(
        'product.brand',
        string='Brand',
        help='Select a brand for this product.'
    )
    brand_line_id = fields.Many2one(
        'product.brand.line',
        string='Brand Line',
        domain="[('brand_id', '=', brand_id)]",
        help='Select a brand line for this product. The options depend on the selected brand.'
    )