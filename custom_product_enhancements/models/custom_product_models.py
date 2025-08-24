from odoo import models, fields

class XProductGender(models.Model):
    _name = 'x_product.gender'
    _description = 'Product Gender'

    name = fields.Char(string='Gender', required=True)

class XProductSubGender(models.Model):
    _name = 'x_product.sub_gender'
    _description = 'Product Sub Gender'

    name = fields.Char(string='Sub Gender', required=True)
    x_gender_id = fields.Many2one('x_product.gender', string='Gender')

class XProductSexGroup(models.Model):
    _name = 'x_product.sex_group'
    _description = 'Product Sex Group'

    name = fields.Char(string='Sex Group', required=True)

class XProductSeason(models.Model):
    _name = 'x_product.season'
    _description = 'Product Season'

    name = fields.Char(string='Season', required=True)

class XProductColor(models.Model):
    _name = 'x_product.color'
    _description = 'Product Color'

    name = fields.Char(string='Color', required=True)

class XProductWamaType(models.Model):
    _name = 'x_product.wama_type'
    _description = 'Product Wama Type'

    name = fields.Char(string='Wama Type', required=True)

class XProductProductDetail(models.Model):
    _name = 'x_product.product_detail'
    _description = 'Product Detail'

    name = fields.Char(string='Product Detail', required=True)

class XProductMaterial(models.Model):
    _name = 'x_product.material'
    _description = 'Product Material'

    name = fields.Char(string='Material', required=True)

class XProductCollection(models.Model):
    _name = 'x_product.collection'
    _description = 'Product Collection'

    name = fields.Char(string='Collection', required=True)
