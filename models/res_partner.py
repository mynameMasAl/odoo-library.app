from odoo import models, fields

class ResPartner(models.Model):
    _inherit = 'res.partner'
    
    is_book_author = fields.Boolean(string='Is Book Author', default=False)
    book_count = fields.Integer(string='Total Books Authored', compute='_compute_book_count')
    
    is_sponsor = fields.Boolean(string='Is a Sponsor', default=False)    
    sponsor_weight = fields.Integer(string='Sponsor Weight', default=0)
    
    author_weight = fields.Integer(
        string='Author Weight',
        default=0, 
    )
    
    
    def _compute_book_count(self):
        for partner in self:
            partner.book_count = self.env['library.book'].search_count([
                ('author_ids', 'in', partner.id)
            ])

    organization_id = fields.Many2one(
        'library.organization', 
        string='Organization'
)