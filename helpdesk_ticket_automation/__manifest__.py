{
    'name': 'Helpdesk Ticket Automation',
    'version': '1.0',
    'category': 'Helpdesk',
    'summary': 'Automates helpdesk ticket stage change upon assignment.',
    'description': """
        This module automates the helpdesk ticket stage change.
        When a ticket is assigned to a user, its stage is automatically set to 'In Progress'.
    """,
    'author': 'Your Name',
    'depends': ['helpdesk'],
    'data': [],
    'installable': True,
    'application': False,
    'auto_install': False,
}