from odoo import models,fields
class VendorBid(models.Model):
   _name = 'vendor.bid'
   _description= 'Vendor Bid'

   rfq_id = fields.Many2one( 'purchase.order', string = 'RFQ',required = True)
   vendor_id = fields.Many2one( 'res.partner', string = 'Vendor',required = True )
   price = fields.Float( string = 'Bid Price')
   selected = fields.Boolean( string = 'Selected' )

