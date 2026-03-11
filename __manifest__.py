{
    'name': "Library Management",

    'summary': """
        Short (1 phrase/line) summary of the module's purpose, used as
        subtitle on modules listing or apps.openerp.com""",

    'description': """
        Long description of module's purpose
    """,

    'author': "Alvin",
    'website': "http://www.yourcompany.com",

    'category': 'Services/Library',
    'version': '0.1',

    'depends': ['base'],

    'data': [
        'security/ir.model.access.csv',
        'views/views.xml',
        'views/templates.xml',
        'views/res_partner_view.xml',
        'reports/book_report.xml',
    ],

    'demo': [
        'demo/demo.xml',
    ],

    'application': True,  
    'installable': True,
}