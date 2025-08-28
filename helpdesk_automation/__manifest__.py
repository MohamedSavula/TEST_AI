{
    'name': 'Helpdesk Automation',
    'version': '1.0',
    'category': 'Helpdesk',
    'summary': 'Automates Helpdesk ticket stage to In Progress when assigned.',
    'description': """
        This module provides automation for Odoo Helpdesk tickets.
        When a ticket is assigned to a user, its stage is automatically set to 'In Progress'.
    """,
    'author': 'Your Name',
    'depends': ['helpdesk'],
    'data': [],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}