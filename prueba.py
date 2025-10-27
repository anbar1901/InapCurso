from docling.document_converter import DocumentConverter

# Ruta al PDF de prueba
pdf_path = "ejemplo.pdf"

# Crear el convertidor
converter = DocumentConverter()

# Convertir el documento
result = converter.convert(pdf_path)

# Exportar contenido como JSON
data = result.document.export_to_json()
print("✅ Conversión exitosa. Ejemplo de salida:")
print(data[:500])  # muestra solo los primeros 500 caracteres

