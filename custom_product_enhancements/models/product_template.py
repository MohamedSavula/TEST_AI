from odoo import fields, models

class ProductTemplate(models.Model):
    _inherit = 'product.template'

    x_gender_id = fields.Many2one('x_product.gender', string='Gender')
    x_sub_gender_id = fields.Many2one('x_product.sub_gender', string='Sub Gender')
    x_sex_group_id = fields.Many2one('x_product.sex_group', string='Sex Group')
    x_season_id = fields.Many2one('x_product.season', string='Season')
    x_color_id = fields.Many2one('x_product.color', string='Color')
    x_wama_type_id = fields.Many2one('x_product.wama_type', string='Wama Type')
    x_product_detail_id = fields.Many2one('x_product.product_detail', string='Product Detail')
    x_model_number = fields.Char(string='Model Number')
    x_brand_code = fields.Char(string='Brand Code')
    x_division = fields.Char(string='Division')
    x_breakout = fields.Char(string='Breakout')
    x_shopify_tags = fields.Text(string='Shopify Tags')
    x_material_id = fields.Many2one('x_product.material', string='Material')
    x_composition = fields.Text(string='Composition')
    x_collection_ids = fields.Many2many('x_product.collection', string='Collections')
    x_model_name = fields.Char(string='Model Name')
    x_brand_language1 = fields.Char(string='Brand Language 1')
    x_brand_language2 = fields.Char(string='Brand Language 2')
    x_internal_notes = fields.Text(string='Internal Notes')
    x_hs_code = fields.Char(string='HS Code')
