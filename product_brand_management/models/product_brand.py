from odoo import fields, models

class ProductBrand(models.Model):
    _name = 'product.brand'
    _description = 'Product Brand'

    name = fields.Char('Brand', required=True)
    description = fields.Text('Description')

class ProductBrandLine(models.Model):
    _name = 'product.brand.line'
    _description = 'Product Brand Line'

    name = fields.Char('Brand Line', required=True)
    brand_id = fields.Many2one('product.brand', string='Brand', required=True)
    description = fields.Text('Description')