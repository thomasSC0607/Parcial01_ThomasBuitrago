## Diseño original

Existe un único microservicio (factorial_service) que:

- Recibe un número vía URL.

- Calcula su factorial.

- Determina si el resultado es par o impar.

- Devuelve un JSON con la información al cliente.

- Toda la lógica está contenida dentro de un solo servicio.

No existe persistencia ni comunicación externa.

Ahora el sistema debe guardar un historial de los cálculos realizados (número, factorial, etiqueta y fecha).
Para mantener una arquitectura limpia y escalable, se introduce un segundo microservicio responsable de almacenar esta información en una base de datos externa.

## Nuevo diseño propuesto
a) Separación de responsabilidades

factorial_service → realiza el cálculo y devuelve el resultado.

history_service → recibe datos vía API REST y los guarda en la base de datos (por ejemplo, PostgreSQL o MongoDB).

Cada uno se ejecuta de forma independiente y se comunica vía HTTP (REST API).

b) Flujo de interacción

El usuario hace una solicitud:

`GET /factorial/5`

al servicio principal (factorial_service).

El servicio calcula el factorial:

{
  "numero": 5,
  "factorial": 120,
  "etiqueta": "par"
}


Antes de responder al usuario, el factorial_service envía una petición POST al history_service:

POST /history
Content-Type: application/json
{
  "numero": 5,
  "factorial": 120,
  "etiqueta": "par"
}


El history_service recibe el JSON y lo guarda en su base de datos:

INSERT INTO historial (numero, factorial, etiqueta, fecha)
VALUES (5, 120, 'par', NOW());


Luego el factorial_service responde al cliente con el resultado original.

4. Cambios técnicos en el código

En el factorial_service, se agregaría una comunicación HTTP con el otro servicio usando la librería requests

6. Beneficios de esta arquitectura

Desacoplamiento	Cada servicio tiene una única responsabilidad: cálculo o almacenamiento.
Escalabilidad	Se pueden escalar de forma independiente según la carga (más cálculos o más registros).
Mantenibilidad	Cambiar la base de datos o la lógica de almacenamiento no afecta al servicio de cálculo.
Reutilización	El history_service puede ser usado por otros servicios que generen cálculos distintos.
Tolerancia a fallos	Si el servicio de historial falla, el cálculo aún puede responder al usuario.

7. Posibles mejoras futuras

- Implementar mensajería asíncrona (RabbitMQ o Kafka) para enviar los datos sin bloquear la respuesta al cliente.

- Añadir autenticación entre servicios (por ejemplo, tokens JWT).

- Integrar Docker Compose para levantar ambos servicios y la base de datos con un solo comando.

- Sustituir la lista en memoria por una base de datos persistente como PostgreSQL o MongoDB.

## Conclusión

Si el microservicio de cálculo tuviera que comunicarse con otro para almacenar el historial:

Se transformaría la arquitectura en un sistema distribuido de dos microservicios independientes, comunicados por HTTP (REST), donde el primero realiza el cálculo y el segundo administra la persistencia.

Esta separación mejora la escalabilidad, el mantenimiento y la extensibilidad del sistema en entornos de microservicios.