import threading

from flask import Flask, jsonify, g, request
from flask_cors import CORS
from dotenv import load_dotenv
from werkzeug.middleware.proxy_fix import ProxyFix
import os, sys
import time

from routes.invoice_route import invoice_bp
from routes.items_route import items_bp
from routes.item_route import item_bp
from routes.ordenes_route import ordenes_bp
from routes.entrega_route import entrega_bp
from routes.importar_route import import_bp
from routes.numeroslpn_route import numeroslpn_bp
from routes.ultimolpn_route import ultimolpn_bp
from routes.entregaVAS_route import entregavas_bp
from routes.entregarpicking_route import entregarpicking_bp
from routes.reporteEntregaVAS_route import reporteentrega_bp
from routes.entradaMercancia_route import entrada_bp
from routes.ordenesLogistica_route import ordenLogistica_bp
from routes.detallePicking_route import detallepicking_bp
from routes.imagenProducto_route import imagenproducto_bp
from routes.obtenerEntregaOV_route import obtenerentregaov_bp
from routes.solicitudTraslados_route import solicitudtraslado_bp
from routes.detalleTraslados_route import detalletraslado_bp
from routes.ordenesEntregadas_route import ordenesEntregadas_bp
from routes.detalleOrdenEntregada_route import detalleOrdenEntregada_bp
from routes.validarEntrega_route import validarEntrega_bp
from routes.ordenEntregadaValidada_route import ordenEntregadaValidada_bp
from routes.itemEntregado_route import itementregado_bp
from routes.revisarPicking_route import revisarpicking_bp
from routes.cerrarPicking_route import cerrarPicking_bp
from routes.dun14_route import dun14_bp
from routes.itemDun14_route import itemDun14_bp
from utils.logger import configurar_logger
from routes.stockItem_route import stockItem_bp
from routes.ubicacionItem_route import ubicacionItem_bp
from routes.obtenerubicaciones_route import ubicaciones_bp
from routes.pickingReservado_route import pickingReservado_bp
from routes.stockTipoProducto_route import stockTipoProducto_bp
from routes.etiquetaPickingLiberado_route import etiquetaPDF_bp
from routes.etiquetaEAN13_route import etiquetaEAN13_bp
from routes.etiquetaProductoPasillo_route  import etiquetaProductoPasillo_bp
from routes.etiquetaUbicacionPasillo_route import etiquetaUbicacionPasillo_bp
from routes.codigosBarra_route import codigo_barra_bp  
from routes.conductorDespacho_route import conductor_despacho_bp  
from routes.patenteDespacho_route import patente_despacho_bp
from routes.destinosDespacho_route import destinos_despacho_bp
from routes.conductorAsignado_route import conductor_asignado_bp
from routes.repartosDespacho_route import repartos_despacho_bp 
from routes.actualizaConductorDespacho_route import actualiza_conductor_despacho_bp
from routes.estatusConductorDespacho_route import actualiza_estatus_conductor_despacho_bp
from routes.nuevoTransporte_route import nuevoTransporte_bp
from routes.pickingReservadoTipoProducto_route import pickingReservadoTipo_bp
from routes.etiquetaPickingLiberadoTipoProducto_route import etiquetaTipoProdPDF_bp
from routes.finalizarLPN_route import finalizarLPN_bp
from routes.actualizaDimensionProducto_route import actualiza_dimension_producto_bp

load_dotenv()

logger = configurar_logger()
api_name = os.getenv("API_NAME", "API Bodega MCL")

def create_app():
    app = Flask(__name__)

    # Trust one proxy in front of us (adjust x_* if you chain more proxies)
    app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1, x_port=1)

    # CORS: adjust origins for producción
    CORS(app, resources={r"/api/*": {"origins": "*"}})

    @app.before_request
    def log_remote_ip():
        ip = request.headers.get('X-Forwarded-For', request.remote_addr)
        logger.info(f"{api_name} Request from IP: {ip} to {request.path}")

    @app.get('/health')
    def health():
        return jsonify(status='ok')

    def graceful_close_server():
        """Cerrar Waitress sin duplicar la lógica interna de shutdown."""
        server = app.config.get('waitress_server')
        if server:
            try:
                logger.info("Cerrando servidor Waitress (close sockets)...")
                server.close()  # dejar de aceptar nuevas conexiones
                # Importante: NO llamar server.wait(); waitress.run coordina el shutdown
            except Exception as e:
                logger.error(f"Error al cerrar servidor: {e}")

    @app.post('/admin/shutdown')
    def admin_shutdown():
        token = request.headers.get('X-Admin-Token')
        expected = os.getenv('ADMIN_TOKEN')
        if expected and token != expected:
            return jsonify(error='Unauthorized'), 401
        # Programar cierre para después de responder
        def _shutdown():
            # pequeña espera para permitir que la respuesta salga
            time.sleep(0.2)
            graceful_close_server()
        threading.Thread(target=_shutdown, daemon=True).start()
        return jsonify(message='Shutdown scheduled'), 202

    def restart_process():
        """Cerrar sockets y re-ejecutar el proceso."""
        graceful_close_server()
        python = sys.executable
        args = [python] + sys.argv
        logger.info("Reiniciando proceso...")
        os.execv(python, args)

    @app.post('/admin/restart')
    def admin_restart():
        token = request.headers.get('X-Admin-Token')
        expected = os.getenv('ADMIN_TOKEN')
        if expected and token != expected:
            return jsonify(error='Unauthorized'), 401
        threading.Thread(target=restart_process, daemon=True).start()
        return jsonify(message='Restart scheduled'), 202

    # Registrar blueprints
    app.register_blueprint(invoice_bp, url_prefix="/api")
    app.register_blueprint(items_bp, url_prefix="/api")
    app.register_blueprint(item_bp, url_prefix="/api")
    app.register_blueprint(ordenes_bp, url_prefix="/api")
    app.register_blueprint(entrega_bp, url_prefix="/api")
    app.register_blueprint(import_bp, url_prefix="/api")
    app.register_blueprint(numeroslpn_bp, url_prefix="/api")
    app.register_blueprint(ultimolpn_bp, url_prefix="/api")
    app.register_blueprint(entregavas_bp, url_prefix="/api")
    app.register_blueprint(entregarpicking_bp, url_prefix="/api")
    app.register_blueprint(reporteentrega_bp, url_prefix="/api")
    app.register_blueprint(entrada_bp, url_prefix="/api")
    app.register_blueprint(ordenLogistica_bp, url_prefix="/api")
    app.register_blueprint(detallepicking_bp, url_prefix="/api")
    app.register_blueprint(imagenproducto_bp, url_prefix="/api")
    app.register_blueprint(obtenerentregaov_bp, url_prefix="/api")
    app.register_blueprint(solicitudtraslado_bp, url_prefix="/api")
    app.register_blueprint(detalletraslado_bp, url_prefix="/api")
    app.register_blueprint(ordenesEntregadas_bp, url_prefix="/api")
    app.register_blueprint(detalleOrdenEntregada_bp, url_prefix="/api")
    app.register_blueprint(validarEntrega_bp, url_prefix="/api")
    app.register_blueprint(ordenEntregadaValidada_bp, url_prefix="/api")
    app.register_blueprint(itementregado_bp, url_prefix="/api")
    app.register_blueprint(revisarpicking_bp, url_prefix="/api")
    app.register_blueprint(cerrarPicking_bp, url_prefix="/api")
    app.register_blueprint(dun14_bp, url_prefix="/api")
    app.register_blueprint(itemDun14_bp, url_prefix="/api")
    app.register_blueprint(ubicacionItem_bp, url_prefix="/api")
    app.register_blueprint(stockItem_bp, url_prefix="/api")
    app.register_blueprint(ubicaciones_bp, url_prefix="/api")
    app.register_blueprint(pickingReservado_bp, url_prefix="/api")
    app.register_blueprint(stockTipoProducto_bp, url_prefix="/api")
    app.register_blueprint(etiquetaPDF_bp, url_prefix="/api")  # Registro del blueprint de etiqueta PDF
    app.register_blueprint(etiquetaEAN13_bp, url_prefix="/api")
    app.register_blueprint(etiquetaProductoPasillo_bp, url_prefix="/api")  # Registro del blueprint de etiquetaProductoPasillo
    app.register_blueprint(etiquetaUbicacionPasillo_bp, url_prefix="/api")  # Registro del blueprint de etiquetaUbicacionPasillo
    app.register_blueprint(codigo_barra_bp, url_prefix="/api")  # Registro del blueprint de codigosBarra
    app.register_blueprint(conductor_despacho_bp, url_prefix="/api")  # Registro del blueprint de conductores de despacho
    app.register_blueprint(patente_despacho_bp, url_prefix="/api")  # Registro del blueprint de patentes de despacho
    app.register_blueprint(destinos_despacho_bp, url_prefix="/api")  # Registro del blueprint de destinos de despacho
    app.register_blueprint(conductor_asignado_bp, url_prefix="/api")  # Registro del blueprint de conductores asignados
    app.register_blueprint(repartos_despacho_bp, url_prefix="/api")  # Registro del blueprint de repartos de despacho
    app.register_blueprint(actualiza_conductor_despacho_bp, url_prefix="/api")  # Registro del blueprint de actualización de conductor de despacho
    app.register_blueprint(actualiza_estatus_conductor_despacho_bp, url_prefix="/api")  # Registro del blueprint de actualización de estatus de conductor de despacho    
    app.register_blueprint(nuevoTransporte_bp, url_prefix="/api")  # Registro del blueprint de nuevo transporte
    app.register_blueprint(pickingReservadoTipo_bp, url_prefix="/api")  # Registro del blueprint de pickingReservadoTipo
    app.register_blueprint(etiquetaTipoProdPDF_bp, url_prefix="/api") #etiquetas pickingliberado por tipoproducto
    app.register_blueprint(finalizarLPN_bp, url_prefix="/api")
    app.register_blueprint(actualiza_dimension_producto_bp, url_prefix="/api")  # Registro del blueprint de actualización de dimensiones de producto    

    
    # Métricas de tiempo por request
    @app.before_request
    def start_timer():
        g._start_time = time.perf_counter()

    @app.after_request
    def add_duration_header(response):
        try:
            duration_ms = (time.perf_counter() - g._start_time) * 1000
            response.headers["X-Request-Duration-ms"] = f"{duration_ms:.2f}"
            warn_ms = float(os.getenv("LONG_REQUEST_WARN_MS") or 50000)
            if duration_ms > warn_ms:
                logger.warning(f"Request lento ({duration_ms:.0f} ms): {request.method} {request.path}")
        except Exception:
            pass
        return response

    @app.teardown_request
    def log_teardown(exc):
        if exc is not None:
            logger.exception(f"Excepción en request: {exc}")

    @app.route('/')
    def home():
        logger.info("Ruta '/' accedida")
        return 'API Bodega MCL SAPB1'

    # Manejo de errores
    @app.errorhandler(500)
    def error_500(e):
        logger.exception("Error 500")
        return jsonify(error="Error interno del servidor"), 500

    @app.errorhandler(404)
    def error_404(e):
        logger.warning("Ruta no encontrada")
        return jsonify(error="Ruta no encontrada"), 404

    # Config útil para timeouts en rutas (usar en requests hacia SL/DB)
    app.config['REQUESTS_TIMEOUT_SECS'] = float(os.getenv('REQUESTS_TIMEOUT_SECS') or 30.0)

    return app

app = create_app()

if __name__ == '__main__':
    debug = os.getenv('APP_DEBUG', 'False').lower() in ('true', '1', 't')
    port = int(os.getenv('APP_PORT', 5000))
    host = os.getenv('IP_SERVER') #'localhost'

    app.run(host=host, debug=debug, port=port)


