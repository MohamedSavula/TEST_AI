from odoo import fields, models

class ProductTemplate(models.Model):
    _inherit = 'product.template'

    product_brand_id = fields.Many2one(
        'x_product_brand',
        string='Brand',
        help='Select a brand for this product.'
    )
    product_brand_line_id = fields.Many2one(
        'x_product_brand_line',
        string='Brand Line',
        domain="[('brand_id', '=', product_brand_id)]",
        help='Select a brand line for this product. The options depend on the selected brand.'
    )