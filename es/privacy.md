# 熟塾·灵: Política de privacidad

**Fecha de entrada en vigor: 14 de diciembre de 2026 | Versión 1.1**

> Operador: Renpeng Gao (高仁鹏), desarrollador individual
> Correo electrónico de contacto: support@evokeself.com

*Esta es una traducción de cortesía. En caso de conflicto, prevalece la versión en chino.*

Esta política se aplica a la familia de apps Shushu en iOS / iPadOS: «熟塾·专业版» (`com.shushu.learn`), «熟塾·灵» (`com.shushu.cn.soul.learn`) y «Shushu Soul» internacional (`com.shushu.soul.learn`).

## 一、En una frase

**Tus datos de aprendizaje, por defecto, solo se almacenan en tu dispositivo.** Únicamente cuando inicias sesión y utilizas la IA en la nube, el contenido de esa conversación se envía al proveedor del modelo para generar la respuesta; nosotros no almacenamos el contenido de los chats.

## 二、Qué información tratamos

| Categoría | Contenido concreto | Finalidad | ¿Sale del dispositivo? |
|---|---|---|---|
| Datos de aprendizaje | Habilidades, tarjetas, registros de repaso, errores, estadísticas | Prestar las funciones de aprendizaje y repaso | No por defecto; si se activa la sincronización con iCloud, se guardan en tu base de datos privada de iCloud |
| Contenido de las conversaciones | El texto e imágenes que introduces en el chat, así como los fragmentos históricos necesarios para comprender el contexto | Generar respuestas y crear tarjetas automáticamente | Solo cuando inicias sesión y utilizas la IA en la nube se envían al proveedor del modelo; se conserva una copia en el dispositivo |
| Identificador de cuenta | El identificador anónimo de usuario devuelto por el inicio de sesión con Apple (sub), el correo electrónico y el nombre que aceptas compartir en la ventana de inicio de sesión con Apple, y un apodo opcional | Inicio de sesión, identificación entre dispositivos y restauración de compras | Sí, se almacena en nuestros servidores |
| Suscripciones y créditos | Identificador de la transacción, estado de la suscripción, saldo de créditos | Proporcionar los beneficios Pro y la facturación | Sí, se almacenan en nuestros servidores; los pagos los procesa Apple y nosotros **no tenemos acceso** a la información de tu tarjeta de pago |
| Permisos del dispositivo | Notificaciones, micrófono, cámara, fotos, archivos | Recordatorios, entrada por voz, toma de fotos e importación de material | Solo se accede a ellos cuando lo autorizas y según sea necesario; no se sube el carrete original |

**No recopilamos**: ubicación precisa, contactos, calendario, datos de salud, identificador publicitario (IDFA) ni información biométrica. La versión actual **no integra ningún SDK publicitario**.

## 三、Cómo trata la IA en la nube tus conversaciones

1. Cuando envías un mensaje, la App transmite **la entrada de esa vez** y el contexto necesario a nuestro servidor;
2. El servidor la reenvía al proveedor del modelo con las credenciales del modelo (actualmente **DeepSeek (深度求索)**, con servidores situados en China continental), que genera la respuesta;
3. Una vez devuelta la respuesta, el servidor **no escribe en la base de datos ni guarda el contenido de la conversación**; solo registra los contadores de consumo necesarios (para el descuento de créditos y la limitación de frecuencia);
4. El proveedor del modelo trata el contenido que recibe conforme a su propia política de privacidad; no podemos controlar su plazo de conservación, pero no le facilitamos tu identificador de cuenta.

Si no deseas que el contenido salga del dispositivo, puedes: no iniciar sesión, o utilizar el modelo pequeño local / el modo tutor sin conexión, en cuyo caso la conversación se realiza íntegramente en el dispositivo.

## 四、Sincronización con iCloud (opcional, beneficio Pro)

Una vez activada, las tarjetas, los registros de repaso y el perfil del alma se escriben en **la base de datos privada de tu propia cuenta de iCloud** (CloudKit), alojada por Apple, a la que nosotros no podemos acceder. En China continental, iCloud es operado por 云上贵州 (GCBD). Si desactivas la sincronización, los datos solo se conservan en el dispositivo.

## 五、Plazos de conservación

- Datos del dispositivo: hasta que elimines la App o los borres manualmente;
- Datos de la cuenta en el servidor: hasta que elimines tu cuenta; tras la eliminación, se suprimen o anonimizan en un plazo de 30 días;
- Contadores de consumo: se conservan 12 meses para conciliación y control de riesgos.

## 六、Menores de edad

- Este producto está dirigido a estudiantes mayores de 12 años; los usuarios menores de 14 años deben utilizarlo bajo la supervisión de un tutor;
- La versión «熟塾·指导» está destinada al uso de padres y profesores; la versión para estudiantes no incluye chat abierto ni funciones sociales;
- No recopilamos de forma activa el nombre real, el centro educativo ni la dirección de los menores. Los tutores pueden contactarnos para eliminar los datos correspondientes.

## 七、Tus derechos

| Derecho | Cómo ejercerlo |
|---|---|
| Consultar/rectificar | En la App, «Ajustes → 元灵与元力 (Alma y Poder) → Mi información» para consultar y editar los recuerdos de hechos |
| Exportar | Ajustes → Datos y privacidad → Exportar (JSON) |
| Eliminar los datos del dispositivo | Ajustes → Datos y privacidad → Borrar, o eliminar la App |
| Eliminar la cuenta | Ajustes → Cuenta y suscripción → Eliminar cuenta (eliminación en el servidor + revocación de la autorización de Apple; los datos de aprendizaje del dispositivo se conservan y tú decides si los borras) |
| Reclamaciones | Envía un correo a la dirección de contacto indicada arriba; responderemos en un plazo de 15 días hábiles |

## 八、Seguridad

- Las transmisiones utilizan HTTPS/TLS;
- Las credenciales criptográficas del servidor (claves del modelo) se almacenan cifradas con AES-256-GCM;
- El acceso a la base de datos requiere autorización y las operaciones de mantenimiento quedan registradas;
- En caso de incidente de seguridad de los datos, te lo comunicaremos conforme a la ley y lo notificaremos a las autoridades de supervisión.

## 九、Actualizaciones de la política

Los cambios sustanciales se notificarán mediante una ventana emergente en la App y se actualizará la fecha de entrada en vigor en esta página. El uso continuado implica la aceptación de la política actualizada.

## 十、Contacto

- Correo electrónico: support@evokeself.com
