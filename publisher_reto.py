import time
import random
import json
import paho.mqtt.client as mqtt

# Configuración del Broker Público de Pruebas
BROKER = "broker.hivemq.com"
PUERTO = 1883
BASE_TOPIC = "unmsm/callao/camara"

def conectar_mqtt():
    # Inicializar cliente MQTT utilizando la API moderna v2
    client = mqtt.Client(callback_api_version=mqtt.CallbackAPIVersion.VERSION2)
    print(f"Conectando al broker {BROKER}...")
    client.connect(BROKER, PUERTO, 60)
    return client

def main():
    cliente = conectar_mqtt()
    cliente.loop_start() # Iniciar el bucle de red de fondo
    
    camaras = [101, 102]
    
    try:
        iteracion = 0
        while True:
            for camara_id in camaras:
                iteracion += 1
                topico = f"{BASE_TOPIC}/{camara_id}/telemetria"
                
                # Simular lecturas normales para la cámara
                temperatura = round(random.uniform(-10.0, -1.0), 2)
                
                # Provocar fallas intencionales cada 5 iteraciones
                if iteracion % 5 == 0:
                    if random.choice([True, False]):
                        temperatura = 500.0 # Fuera del rango de un sensor normal
                    else:
                        temperatura = "ERROR_TEXT" # Fallo de tipo de dato
                
                datos_sensor = {
                    "sensor_id": camara_id,
                    "timestamp": time.time(),
                    "valor": temperatura,
                    "unidad": "Celsius"
                }
                
                # Serializar diccionario a JSON string
                mensaje = json.dumps(datos_sensor)
                
                # Publicar el mensaje con QoS 1 (Asegurar entrega)
                info = cliente.publish(topico, mensaje, qos=1)
                info.wait_for_publish() # Bloquear hasta asegurar el envío
                
                print(f"[PUBLISHER] Enviado a {topico}: {mensaje}")
                time.sleep(2) # Esperar 2 segundos entre lecturas
                
    except KeyboardInterrupt:
        print("\nDeteniendo publicador...")
        
    finally:
        cliente.loop_stop()
        cliente.disconnect()

if __name__ == "__main__":
    main()
