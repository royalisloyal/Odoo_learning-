from odoo import models, fields, api

class LibraryBookExtension(models.Model):
    _inherit='library.book'

    last_borrowed_date = fields.Date(string='Last Borrow Date')