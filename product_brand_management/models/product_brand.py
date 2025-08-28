from odoo import fields, models

class ProductBrand(models.Model):
    _name = 'x_product_brand'
    _description = 'Product Brand'

    name = fields.Char('Brand', required=True)
    description = fields.Text('Description')

class ProductBrandLine(models.Model):
    _name = 'x_product_brand_line'
    _description = 'Product Brand Line'

    name = fields.Char('Brand Line', required=True)
    brand_id = fields.Many2one('x_product_brand', string='Brand', required=True)
    description = fields.Text('Description')