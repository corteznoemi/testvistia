# -*- coding: utf-8 -*-
# from odoo import http


# class NySitoWeb(http.Controller):
#     @http.route('/ny_sito_web/ny_sito_web', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/ny_sito_web/ny_sito_web/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('ny_sito_web.listing', {
#             'root': '/ny_sito_web/ny_sito_web',
#             'objects': http.request.env['ny_sito_web.ny_sito_web'].search([]),
#         })

#     @http.route('/ny_sito_web/ny_sito_web/objects/<model("ny_sito_web.ny_sito_web"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('ny_sito_web.object', {
#             'object': obj
#         })

