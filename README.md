# Automatización de Urban Routes - Sprint 8

## Descripción del proyecto
Este proyecto contiene pruebas automatizadas para validar el flujo completo de solicitud de un taxi en la aplicación **Urban Routes**. La automatización cubre todos los pasos esenciales que un usuario real realizaría:

- Configuración de direcciones de origen y destino
- Selección de la tarifa Comfort
- Registro y verificación del número de teléfono mediante código SMS
- Agregado de método de pago (tarjeta de crédito)
- Especificación de preferencias: mensaje para el conductor, manta, pañuelos y helados
- Confirmación del pedido

El objetivo es garantizar que todas las funcionalidades críticas de la aplicación funcionen correctamente mediante pruebas automatizadas confiables.

## Tecnologías y técnicas utilizadas
- **Lenguaje**: Python 3
- **Framework de automatización**: Selenium WebDriver
- **Patrón de diseño**: Page Object Model (POM) para mantener el código limpio, modular y mantenible
- **Localizadores**: Uso de múltiples estrategias (`By.ID`, `By.CLASS_NAME`, `By.XPATH`) para robustez
- **Gestión de esperas**: `WebDriverWait` con condiciones explícitas para manejar elementos dinámicos
- **Manejo de datos sensibles**: Función personalizada `retrieve_phone_code()` que intercepta códigos SMS desde los logs del navegador
- **Organización de pruebas**: Pruebas independientes y encadenadas para fácil mantenimiento y depuración

## Cómo ejecutar las pruebas

### Requisitos previos
- Python 3.8 o superior instalado
- Google Chrome actualizado
- Acceso a un enlace activo de Urban Routes (generado desde la plataforma TripleTen)

### Instalación
1. Clona o descarga este repositorio
2. Navega al directorio del proyecto en tu terminal
3. Instala las dependencias:
   ```bash
   pip install selenium pytest