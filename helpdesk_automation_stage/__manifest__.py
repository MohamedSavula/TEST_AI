{
    'name': 'Helpdesk Automation Stage',
    'version': '1.0',
    'category': 'Helpdesk',
    'summary': 'Automates helpdesk ticket stage change to In Progress upon assignment.',
    'depends': ['helpdesk'],
    'data': [
        'data/helpdesk_automation_data.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}