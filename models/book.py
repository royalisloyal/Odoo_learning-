from odoo import models, fields, api
from odoo.exceptions import ValidationError


class LibraryBook(models.Model):
    _name = 'library.book'
    _description = 'Library Book'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'sequence, name'
    _rec_name = 'name'


    # SQL CONSTRAINT

    _sql_constraints = [
        ('unique_isbn', 'unique(isbn)', 'ISBN must be unique!')
    ]

    # BASIC INFO

    name = fields.Char(string='Title', required=True, default='New', tracking=True)
    sequence = fields.Integer(default=10)

    isbn = fields.Char(string="ISBN")

    description = fields.Text()
    html_content = fields.Html()
    cover_image = fields.Image()

    document_file = fields.Binary(attachment=True)


    # BUSINESS FIELDS
  
    total_copies = fields.Integer(default=1)
    available_copies = fields.Integer(
        compute="_compute_available_copies",
        store=True
    )

    cost_price = fields.Float()
    discount = fields.Float(default=0.0)

    publisher = fields.Char()

   
    # RELATIONS
 
    category_id = fields.Many2one('library.category', string="Category")
    supplier_id = fields.Many2one('res.partner')
    company_id = fields.Many2one(
        'res.company',
        default=lambda self: self.env.company
    )

    author_ids = fields.Many2many('res.partner')

    borrow_ids = fields.One2many('library.borrow', 'book_id')

    line_ids = fields.One2many(
        'library.book.line',
        'book_id',
        string="Lines"
    )


    # COMPUTED FIELDS

    total = fields.Float(
        compute="_compute_total",
        store=True
    )

    borrow_count = fields.Integer(
        compute="_compute_borrow_count"
    )

    state = fields.Selection([
        ('available', 'Available'),
        ('borrowed', 'Borrowed'),
        ('unavailable', 'Unavailable')
    ],
        compute="_compute_state",
        store=True
    )

   
    # CONSTRAINT (OPTIONAL EXTRA)

    @api.constrains('isbn')
    def _check_isbn_unique(self):
        for rec in self:
            if rec.isbn:
                duplicate = self.search([
                    ('isbn', '=', rec.isbn),
                    ('id', '!=', rec.id)
                ], limit=1)

                if duplicate:
                    raise ValidationError("ISBN must be unique!")

   
    # COMPUTE METHODS
 
    @api.depends('line_ids.amount', 'discount')
    def _compute_total(self):
        for rec in self:
            subtotal = sum(rec.line_ids.mapped('amount'))
            rec.total = subtotal * (1 - rec.discount / 100)

    @api.depends('borrow_ids.state', 'total_copies')
    def _compute_available_copies(self):
        for rec in self:
            borrowed = rec.borrow_ids.filtered(
                lambda b: b.state == 'borrowed'
            )
            rec.available_copies = rec.total_copies - len(borrowed)

    @api.depends('available_copies', 'total_copies')
    def _compute_state(self):
        for rec in self:
            if rec.total_copies <= 0:
                rec.state = 'unavailable'
            elif rec.available_copies > 0:
                rec.state = 'available'
            else:
                rec.state = 'borrowed'

    def _compute_borrow_count(self):
        for rec in self:
            rec.borrow_count = len(rec.borrow_ids)


    # ACTION METHOD (IMPORTANT)

    def action_view_borrows(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Borrows',
            'res_model': 'library.borrow',
            'view_mode': 'list,form',
            'domain': [('book_id', '=', self.id)],
        }