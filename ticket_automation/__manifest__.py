{
    'name': 'Ticket Automation',
    'version': '1.0',
    'category': 'Helpdesk',
    'summary': 'Automates ticket state change to In Progress when assigned.',
    'depends': ['helpdesk'],
    'data': [
        'data/ticket_automation_data.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}