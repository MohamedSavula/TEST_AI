from odoo import models

class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'

    def _get_sale_order_line_multiline_description_variants(self):
        ''' Hook for extension to add product variants to the product description.
        '''
        res = super()._get_sale_order_line_multiline_description_variants()
        if self.product_id and self.product_id.product_template_attribute_value_ids:
            # Add product attributes to the description
            attribute_values = self.product_id.product_template_attribute_value_ids
            description_parts = [res]
            for attr_val in attribute_values:
                description_parts.append(f'{attr_val.attribute_id.name}: {attr_val.name}')
            res = '\n'.join(description_parts)
        return res
