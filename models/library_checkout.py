from odoo import models, fields, api
from odoo.exceptions import ValidationError

class LibraryCheckout(models.Model):
    _name = 'library.checkout'
    _description = 'Book Checkout Transaction'  
    
    name = fields.Char(string='Nomor Peminjaman', required=True, default='New')
    member_id = fields.Many2one('res.partner', string='Peminjam', required=True)
    book_id = fields.Many2one('library.book', string='Judul Buku', required=True)
    
    checkout_date = fields.Date(string='Tanggal Pinjam', default=fields.Date.context_today)
    return_date = fields.Date(string='Tenggat Kembali')
    
    state = fields.Selection([
        ('draft', 'Draft'),
        ('borrowed', 'Dipinjam'),
        ('returned', 'Dikembalikan')
    ], string='Status', default='draft')
    
    def action_confirm_checkout(self):
        for record in self:
            record.state = 'borrowed'
    
    def action_return_book(self):
        for record in self:
            record.state = 'returned'
            
    @api.constrains('checkout_date', 'return_date')
    def _check_dates(self):
        for record in self:
            if record.checkout_date and record.return_date:
                if record.return_date < record.checkout_date:
                    raise ValidationError("Tanggal kembali harus setelah tanggal pinjam.")