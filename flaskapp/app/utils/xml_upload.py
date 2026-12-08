# flaskapp/app/utils/xml_upload.py
"""Limpieza de XML subidos por el usuario (CFDI de facturas y complementos)."""
import codecs


def normalizar_xml(contenido: bytes):
    """Regresa el XML listo para guardar o None si no parece un XML.

    Muchos PAC/aseguradoras generan el CFDI con BOM (UTF-8 o UTF-16) o con
    espacios/saltos de línea antes de la primera etiqueta; con eso el archivo
    es válido pero no "empieza con <" y se rechazaba como inválido.
    """
    if not contenido:
        return None
    if contenido.startswith((codecs.BOM_UTF16_LE, codecs.BOM_UTF16_BE)):
        try:
            contenido = contenido.decode('utf-16').encode('utf-8')
        except UnicodeError:
            return None
    if contenido.startswith(codecs.BOM_UTF8):
        contenido = contenido[len(codecs.BOM_UTF8):]
    contenido = contenido.lstrip()
    if not contenido.startswith(b'<'):
        return None
    return contenido
