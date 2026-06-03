# Respuestas del Cuestionario de Evaluación y Coevaluación

**1. Pregunta Crítica: ¿Por qué no es viable utilizar una arquitectura síncrona HTTP REST para interconectar 1,000 sensores industriales que reportan datos cada 2 segundos? Justifique su respuesta basándose en hilos de ejecución de servidor y sobrecarga de paquetes.**

No es viable por dos razones principales:
*   **Sobrecarga de red:** HTTP envía demasiados datos extra en los encabezados (>500 bytes) para un mensaje muy pequeño. Multiplicado por miles de sensores, saturaría la red, mientras que MQTT envía solo 2 bytes extra.
*   **Bloqueo del servidor HTTP:** HTTP es síncrono. Manejar miles de peticiones simultáneas cada 2 segundos bloquearía al servidor y requeriría muchos recursos computacionales. MQTT usa un intermediario (Pub/Sub) para recibir todo de forma asíncrona sin saturarse.

**2. Pregunta Práctica: Explique en qué escenarios de desarrollo de software es imperativo utilizar el nivel QoS 2 en lugar de QoS 0.**

Es vital utilizar QoS 2 ("Exactamente una vez") en sistemas donde duplicar o perder un mensaje causaría problemas graves o pérdidas financieras, como:
*   **Sistemas financieros:** Para evitar que un pago se registre dos veces si la señal de red falla.
*   **Sector salud:** Para que un dispensador automático de medicinas dé la dosis exacta, sin repetir.
*   **Maquinaria industrial:** Al enviar un comando de emergencia (como apagar una válvula), no puede perderse ni ejecutarse varias veces.

**3. Reflexión Ética/RSU: El uso ineficiente de protocolos de red aumenta el procesamiento en centros de datos, incrementando la huella de carbono. ¿Cómo contribuye el diseño de protocolos eficientes como MQTT a la sostenibilidad tecnológica de las regiones rurales del Perú?**

Un diseño eficiente como el de MQTT ayuda en las zonas rurales del Perú de las siguientes maneras:
*   **Funciona en redes pobres:** Puede transmitir datos sin problemas incluso con señales débiles o intermitentes (como satélite o 2G).
*   **Ahorro de batería:** Al transmitir poco peso (pocos bytes), los sensores gastan muy poca batería o energía solar, reduciendo la contaminación electrónica (se descartan menos baterías).
*   **Reduce los servidores:** Al hacer la red tan eficiente, se necesitan servidores más pequeños y que gastan menos electricidad, bajando la huella de carbono de los centros de datos. 
