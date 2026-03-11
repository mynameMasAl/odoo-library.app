from odoo import models, fields, api
from odoo.exceptions import ValidationError

class LibraryBook(models.Model):
    _name = 'library.book'
    _description = 'Book'

    name = fields.Char('Title', required=True)
    date_published = fields.Date('Published Date', required=True)
    isbn = fields.Char('ISBN', required=True)
    active = fields.Boolean('Active', default=True)
    image = fields.Binary('Cover')
    publisher_id = fields.Many2one('res.partner', string='Publisher', required=True)
    author_ids = fields.Many2many('res.partner', string='Authors', required=True)
    cost_price = fields.Float('Book Cost')
    number_pages = fields.Float('Number of Pages', required=True)
    
    category_id = fields.Many2one('library.category', string='category', required=True)
    sponsor_id = fields.Many2one(
        'res.partner',
        string='Sponsor',
        domain="[('is_sponsor', '=', True)]"
    )
    
    basic_score = fields.Float(
        string='Basic Score',
        compute='_compute_basic_score',
        store=True, #masuk database
        readonly=True 
    )
    
    final_score = fields.Float(
        string='Final Score',
        compute='_compute_final_score',
        store=True,
        readonly=True
    )       
    @api.depends('date_published', 'sponsor_id', 'sponsor_id.sponsor_weight') 
    def _compute_basic_score(self):
        for book in self:   
            score = 0.0
            if book.date_published:
                year = book.date_published.year
                if year < 2000:
                    score += 5
                elif 2000 <= year <= 2019:
                    score += 10
                else: # year >= 2020:
                    score += 15
            
            if book.sponsor_id:
                score += (book.sponsor_id.sponsor_weight * 0.5)
            book.basic_score = score
    
    @api.depends('basic_score', 'author_ids', 'author_ids.author_weight')
    def _compute_final_score(self):
        for book in self:
            total_author_weight = sum(author.author_weight for author in book.author_ids)
            total_org_weight = sum(author.organization_id.weight for author in book.author_ids if author.organization_id)
            book.final_score = book.basic_score + total_author_weight + total_org_weight

    @api.constrains('date_published')
    def check_publication_year(self):
        for record in self:
            if record.date_published and record.date_published.year < 1990:
                raise ValidationError('Publication year must be after 1990!')
