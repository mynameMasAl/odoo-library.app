from odoo import models, fields, api
class Organization(models.Model):
    _name = 'library.organization'
    _description = 'Organization'
    
    name = fields.Char('Name', required=True)
    weight = fields.Integer('Organization Weight')
    description = fields.Text('Description')
    
    member_ids= fields.One2many(
        'res.partner',
        'organization_id',
        string='Members'
    )
        
    book_ids = fields.Many2many(
        'library.book', 
        string='Authored Books',    
        compute='_compute_books' ,
        store=True
    )
    
    @api.depends('member_ids')
    def _compute_books(self):
        for org in self:
            if org.member_ids:
                books = self.env['library.book'].search([('author_ids', 'in', org.member_ids.ids)])
                org.book_ids = books
            else:
                org.book_ids = False
    