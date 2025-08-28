{
    'name': 'Product Brand Management',
    'version': '1.0',
    'category': 'Sales/Product',
    'summary': 'Adds Brand and Brand Line fields to products for better classification and reporting.',
    'description': """
        This module introduces:
        - Product Brand (x_product_brand) model
        - Product Brand Line (x_product_brand_line) model
        - Integration with product.template and sale.order.line
        - UI enhancements for brand selection and sales reporting.
    """,
    'author': 'Your Name/Company',
    'depends': ['product', 'sale'],
    'data': [
        'security/ir.model.access.csv',
        'views/product_brand_views.xml',
        'views/product_template_views.xml',
        'models/sale_report.py',
        'views/sale_report_views.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}