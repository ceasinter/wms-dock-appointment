# Gestión de Andenes y Control de Patio en CEDIS (Odoo 19)
## Prácticas Odoo 19

## Caso de Negocio y Contexto Operativo
En Centros de Distribución (CEDIS) de alto volumen, los flujos estándar de inventario en los ERP gestionan bien las transferencias de mercancía (stock.picking), pero suelen carecer de visibilidad sobre el control de patio, la programación de muelles de carga/descarga y los tiempos de atención. La llegada de camiones sin cita y la falta de registro en los tiempos de descarga generan cuellos de botella, cobros por estadía de transporte y retrasos en la recepción de inventario.
Diseñado a partir de experiencia real dirigiendo operaciones de Centros de Distribución y Cadena de Suministros, este módulo conecta la logística de patio con el módulo de Inventario de Odoo 19, permitiendo a los jefes de bodega asignar andenes, registrar hitos de llegada/descarga y medir indicadores operativos (KPIs) en tiempo real.

## Funcionalidades Principales

* **Maestro de Andenes (wms.dock):** Configuración de muelles de carga y descarga por almacén, clasificados por tipo de operación (Carga Seca, Refrigerado / Cadena de Frío, Cross-Docking) y estado en vivo (Disponible, Ocupado, En Mantenimiento).

* **Asignación Inteligente en Transferencias:**  Extiende el modelo stock.picking para vincular recepciones o despachos con andenes disponibles, hora de cita programada, datos del conductor y placa/patente del vehículo.

  * **Control Automatizado de Tiempos (KPIs):** Botones de flujo rápido en la cabecera de la transferencia (Llegada a Patio, Iniciar en Andén, Finalizar Andén) que bloquean o liberan automáticamente el muelle y calculan la duración exacta de la operación en minutos.asociadas.

* **Seguridad y Control de Acceso (ACL):** Permisos preconfigurados que separan las funciones de operarios de almacén (stock.group_stock_user) de los responsables o jefes de bodega (stock.group_stock_manager).

## Aspectos Técnicos Destacados (Estándares Odoo 19)
* Herencia limpia del modelo stock.picking y extensión de vistas XML mediante xpath sin alterar el código base.
* Sintaxis nativa de interfaz de Odoo 19 (vistas <list>, expresiones dinámicas invisible, widgets de barra de estado y etiquetas visuales badge).
* Campos computados almacenados (@api.depends) para el cálculo preciso de tiempos operativos.
* Validaciones de lógica de negocio (UserError) que impiden asignar andenes ocupados o cerrar operaciones no iniciadas.

## Capturas de Pantalla

### Menú de Andenes
![Menú Andenes](images/menu_andenes.png)

### Creación de Andén
![Creación de Andén](images/creacion_anden.png)

## Asignación de Andén en Recepción
![Asignación de Andén](images/asignacion_anden_recepcion.png)

### Seguimiento de Recibo / Andén
![Seguimiento Andén](images/tracking_anden.png)

### Recibo Validado
![Recibo Validado](images/recibo_validado.png)
