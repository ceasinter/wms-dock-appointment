from odoo import fields, models


class WmsDock(models.Model):
    _name = 'wms.dock'
    _description = 'Andén de Carga y Descarga'
    _order = 'sequence, name'

    name = fields.Char(string='Nombre del Andén', required=True)
    code = fields.Char(string='Código', required=True)
    sequence = fields.Integer(string='Secuencia', default=10)
    warehouse_id = fields.Many2one(
        'stock.warehouse',
        string='Almacén / CEDIS',
        required=True,
        default=lambda self: self.env['stock.warehouse'].search([], limit=1),
    )
    
    dock_type = fields.Selection(
        [
            ('dry', 'Carga Seca'),
            ('cold', 'Refrigerado / Cadena de Frío'),
            ('cross_dock', 'Cross-Docking'),
        ],
        string='Tipo de Operación',
        default='dry',
        required=True,
    )
    
    state = fields.Selection(
        [
            ('available', 'Disponible'),
            ('occupied', 'Ocupado'),
            ('maintenance', 'En Mantenimiento'),
        ],
        string='Estado Actual',
        default='available',
        required=True,
    )
    
    active = fields.Boolean(default=True)
    notes = fields.Text(string='Observaciones Operativas')
