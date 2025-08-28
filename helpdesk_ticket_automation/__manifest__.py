{
    'name': 'Helpdesk Ticket Automation',
    'version': '1.0',
    'category': 'Helpdesk',
    'summary': 'Automates helpdesk ticket status update on assignee assignment.',
    'depends': ['helpdesk'],
    'data': [
        'views/helpdesk_ticket_views.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}
