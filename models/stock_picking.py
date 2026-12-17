from odoo import api, fields, models, _
from odoo.exceptions import UserError


class StockPicking(models.Model):
    _inherit = 'stock.picking'

    dock_id = fields.Many2one(
        'wms.dock',
        string='Andén Asignado',
        tracking=True,
        domain="[('state', '!=', 'maintenance')]",
    )
    driver_name = fields.Char(string='Nombre del Conductor')
    vehicle_plate = fields.Char(string='Placa / Patente Vehículo')
    dock_appointment_date = fields.Datetime(string='Cita Programada')
    yard_arrival_time = fields.Datetime(string='Llegada a Patio', readonly=True)
    unload_start_time = fields.Datetime(string='Inicio Carga/Descarga', readonly=True)
    unload_end_time = fields.Datetime(string='Fin Carga/Descarga', readonly=True)
    operation_duration_minutes = fields.Float(
        string='Tiempo en Andén (Min)',
        compute='_compute_operation_duration',
        store=True,
    )

    @api.depends('unload_start_time', 'unload_end_time')
    def _compute_operation_duration(self):
        for picking in self:
            if picking.unload_start_time and picking.unload_end_time:
                delta = picking.unload_end_time - picking.unload_start_time
                picking.operation_duration_minutes = round(delta.total_seconds() / 60.0, 2)
            else:
                picking.operation_duration_minutes = 0.0

    def action_register_yard_arrival(self):
        for picking in self:
            picking.yard_arrival_time = fields.Datetime.now()

    def action_start_dock_operation(self):
        for picking in self:
            if not picking.dock_id:
                raise UserError(_('Debe asignar un Andén antes de iniciar la operación.'))
            if picking.dock_id.state == 'occupied':
                raise UserError(_('El andén seleccionado ya se encuentra ocupado.'))
            picking.unload_start_time = fields.Datetime.now()
            picking.dock_id.state = 'occupied'

    def action_end_dock_operation(self):
        for picking in self:
            if not picking.unload_start_time:
                raise UserError(_('No puede finalizar una operación que no ha iniciado.'))
            picking.unload_end_time = fields.Datetime.now()
            if picking.dock_id:
                picking.dock_id.state = 'available'
