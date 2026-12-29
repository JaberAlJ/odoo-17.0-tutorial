{
    'name': 'Real Estate',
    'version': '1.0',
    'category': 'Real Estate/Brokerage',
    'sequence': 10,
    'summary': 'The Real Estate Advertisement',
    'description': "",
    'author': 'Jaber Al Jabri',
    'license': 'LGPL-3',
    'depends': ['base', 'web'],
    'data': [
        # Security
        'security/security.xml',
        'security/ir.model.access.csv',
        # Model data
        'data/estate_property_type_data.xml',
        # Views
        'views/estate_property_offer_views.xml',
        'views/estate_property_tag_views.xml',
        'views/estate_property_type_views.xml',
        'views/estate_property_views.xml',
        'views/estate_res_users_views.xml',
        'views/estate_menus.xml',   # Depends on actions in views.
        # Reports
        'report/estate_property_templates.xml',
        'report/estate_property_reports.xml',
    ],
    'demo': [
        'demo/estate_property_demo.xml',
    ],
    'css': [],
    'installable': True,
    'application': True,
    'auto_install': False,
}
