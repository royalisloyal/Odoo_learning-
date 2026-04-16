from odoo import models, fields


class LibraryBookLine(models.Model):
    _name = 'library.book.line'
    _description = 'Library Book Line'

    book_id = fields.Many2one(
        'library.book',
        string="Book",
        ondelete='cascade'
    )

    amount = fields.Float(string="Amount")