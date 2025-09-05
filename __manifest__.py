{
    'name': 'Setu Project Management',
    'category': 'Inventory',
    'license': 'OPL-1',
    'currency': 'EUR',

    # Author
    'author': 'Setu Consulting Services Pvt. Ltd.',
    'website': 'https://www.setuconsulting.com',
    'support': 'support@setuconsulting.com',

    'summary': """
       Setu Internal ERP 
    """,

    'description': """
        Setu Internal ERP
    """,


    'depends': ['project','hr_timesheet'],
    'data': [
        'security/ir.model.access.csv',
        'views/setu_task_type_views.xml',
        'views/setu_task_entry_type_views.xml',
        'views/setu_project_status_configuration_views.xml',
        'views/project_project_stage_views.xml',
        'views/project_project_views.xml',
        'views/project_task_views.xml',
    ],

    'installable': True,
    'auto_install': False,
    'application': True,
}
