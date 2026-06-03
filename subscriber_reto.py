import json
from datetime import datetime
import paho.mqtt.client as mqtt
from pydantic import BaseModel, Field, ValidationError

# Definimos el esquema de datos esperado usando Pydantic
class LecturaSensor(BaseModel):
    sensor_id: int
    timestamp: float
    valor: float = Field(..., ge=-50.0, le=100.0) # Validación de límites físicos de temperatura
    unidad: str

BROKER = "broker.hivemq.com"
PUERTO = 1883
TOPICO_SUSCRIPCION = "unmsm/callao/camara/+/telemetria"

def registrar_error(mensaje_error):
    with open("log_errores.txt", "a", encoding="utf-8") as archivo:
        tiempo_actual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        archivo.write(f"[{tiempo_actual}] ERROR: {mensaje_error}\n")

# Callback cuando el cliente recibe una confirmación de conexión (CONNACK) del broker
def on_connect(client, userdata, flags, rc, properties):
    if rc == 0:
        print("Conectado exitosamente al Broker MQTT")
        # Suscribirse al tópico con comodín de un nivel
        client.subscribe(TOPICO_SUSCRIPCION)
        print(f"Suscrito a: {TOPICO_SUSCRIPCION}")
    else:
        print(f"Error de conexión. Código de retorno: {rc}")

# Callback cuando llega un mensaje publicado al tópico suscrito
def on_message(client, userdata, msg):
    raw_payload = msg.payload.decode()
    print(f"\n[SUBSCRIBER] Mensaje recibido en {msg.topic}: {raw_payload}")
    
    try:
        # Intentar transformar de JSON plano a Objeto Validado
        datos_json = json.loads(raw_payload)
        lectura = LecturaSensor(**datos_json)
        
        # Procesar lectura validada y verificar umbral de temperatura (-3.0°C)
        if lectura.valor > -3.0:
            print(f"[PELIGRO] ¡Pérdida de cadena de frío en Cámara {lectura.sensor_id}! Temperatura registrada: {lectura.valor}°C")
        else:
            print(f"-> Datos Validados Correctamente. Cámara ID: {lectura.sensor_id}. Temperatura: {lectura.valor} {lectura.unidad}")
            
    except json.JSONDecodeError as e:
        error_msg = f"JSON Inválido en tópico {msg.topic}. Detalles: {e}\nPayload: {raw_payload}"
        print(f"[ALERTA] {error_msg}")
        registrar_error(error_msg)
    except ValidationError as e:
        error_msg = f"Violación de integridad de datos en tópico {msg.topic}.\nPayload: {raw_payload}\nErrores Pydantic: {e.errors()}"
        print(f"[ALERTA DE SEGURIDAD] Datos descartados. Registrado en log_errores.txt.")
        registrar_error(error_msg)

def main():
    cliente = mqtt.Client(callback_api_version=mqtt.CallbackAPIVersion.VERSION2)
    
    # Asignar los callbacks de eventos de red
    cliente.on_connect = on_connect
    cliente.on_message = on_message
    
    cliente.connect(BROKER, PUERTO, 60)
    
    # Iniciar bucle síncrono infinito para escuchar mensajes de red
    try:
        cliente.loop_forever()
    except KeyboardInterrupt:
        print("\nDeteniendo suscriptor...")
        cliente.disconnect()

if __name__ == "__main__":
    main()
