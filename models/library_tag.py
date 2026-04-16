from odoo import models, fields

class LibraryTag(models.Model):
    _name = 'library.tag'

    name = fields.Char(required=True)