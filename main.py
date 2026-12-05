import re

def escanear_texto(texto):
    """Extrae contactos usando Expresiones Regulares (Regex)"""
    correos = re.findall(r'[\w\.-]+@[\w\.-]+', texto)
    telefonos = re.findall(r'\+?\d[\d -]{8,12}\d', texto)
    enlaces = re.findall(r'https?://[^\s]+', texto)
    
    return {
        "correos": correos,
        "telefonos": telefonos,
        "enlaces": enlaces
    }

if __name__ == "__main__":
    # Simulación de texto procesado por OCR
    texto_ejemplo = """
    Hola, para contrataciones escríbenos a contacto@empresa.com 
    o llámanos al 5512345678.
    Visita nuestro sitio web en https://miempresa.com para más información.
    """
    
    print("=== IMAGE SCANNER (PROTOTIPO OCR + REGEX) ===")
    resultados = escanear_texto(texto_ejemplo)
    
    print("\n[+] Correos detectados:", resultados["correos"])
    print("[+] Teléfonos detectados:", resultados["telefonos"])
    print("[+] Enlaces detectados:", resultados["enlaces"])