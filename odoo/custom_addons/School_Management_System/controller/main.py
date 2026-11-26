from odoo import http
from odoo.http import request


class StudentController(http.Controller):

    @http.route('/api', auth='public', website=True , type='http', csrf=False , methods=['GET', 'POST'])
    def api(self, **kwargs):
        return "Hello, welcome to the School Management System API!"