{
    'name': 'Library Management',
    'version': '1.0',
    'summary': 'Simple Library Management Module',
    'author': 'Name',
    'category': 'Education',
    'depends': ['base','mail'],
    'data': [
        'security/ir.model.access.csv',
        'views/views.xml',
        'views/menu.xml',
        'views/library_extension.xml',
        
    ],
    'installable': True,
    'application': True,
}
