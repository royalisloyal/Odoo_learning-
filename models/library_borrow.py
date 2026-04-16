from odoo import models, fields

class LibraryBorrow(models.Model):
    _name = 'library.borrow'

    book_id = fields.Many2one('library.book')
    partner_id = fields.Many2one('res.partner')
    state = fields.Selection([
        ('borrowed', 'Borrowed'),
        ('returned', 'Returned')
    ], default='borrowed')