from odoo import fields, models

class SaleReport(models.Model):
    _inherit = "sale.report"

    x_brand_id = fields.Many2one(
        'product.brand',
        string='Brand',
        readonly=True
    )
    x_brand_line_id = fields.Many2one(
        'product.brand.line',
        string='Brand Line',
        readonly=True
    )

    def _query(self, with_clause='', fields='{}', groupby='', from_clause=''):
        fields += ", s.x_brand_id as x_brand_id"
        fields += ", s.x_brand_line_id as x_brand_line_id"
        groupby += ", s.x_brand_id"
        groupby += ", s.x_brand_line_id"
        return super(SaleReport, self)._query(with_clause, fields, groupby, from_clause)