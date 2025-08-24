{
    'name': 'Custom Product Enhancements',
    'version': '1.0',
    'category': 'Sales/Product',
    'summary': 'Enhancements for product, sales, and inventory management with Shopify integration.',
    'sequence': 1,
    'depends': [
        'product',
        'sale_management',
        'stock',
        'base',
    ],
    'data': [
        'security/ir.model.access.csv',
        'views/custom_product_models_views.xml',
        'views/product_template_views.xml',
        'views/stock_picking_views.xml',
        'views/sale_order_views.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}