# -*- coding: utf-8 -*-
{
    "name": "Wms Dock Appointment",
    "version": "1.0",
    "category": "Inventory/Inventory",
    "summary": "Gestión de andenes de carga/descarga y tiempos operativos en CEDIS",
    "description": """
        Extiende el módulo de Inventario (stock) para gestionar los muelles/andenes
        de un Centro de Distribución, asignación de transporte, control de llegada
        a patio y medición automática de tiempos de descarga.
    """,
    "author": 'Carlos Amaro',
    "maintainer": "",
    "depends": ["base", "stock"],
    "data": [
    "security/ir.model.access.csv",
    "views/wms_dock_views.xml",
    "views/stock_picking_views.xml"
    ],
    "assets": {},
    "license": "LGPL-3",
    "installable": True,
    "auto_install": False,
    "application": True
}