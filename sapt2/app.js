const $=s=>document.querySelector(s), all=s=>[...document.querySelectorAll(s)]
const paths={
book:'M12 6C9 4 6 4 2 5v14c4-1 7-1 10 1 3-2 6-2 10-1V5c-4-1-7-1-10 1v14',
bank:'M2 9h20L12 3 2 9Zm2 10h16M2 22h20M5 12v4m5-4v4m4-4v4m5-4v4',
code:'m7 7-5 5 5 5m10-10 5 5-5 5m-3-14-4 18',
search:'M17 10a7 7 0 1 1-14 0 7 7 0 1 1 14 0Zm-2 5 6 6',
menu:'M3 6h18M3 12h18M3 18h18',
file:'M5 2h9l5 5v15H5ZM14 2v6h5M8 12h8m-8 4h6',
grid:'M3 4h18v16H3ZM3 9h18M3 14h18M9 9v11',
check:'M4 4h16v16H4Zm4 8 3 3 6-7',
print:'M6 8V3h12v5M6 18H3V8h18v10h-3M6 14h12v8H6Zm10-3h1',
flow:'M4 3h6v6H4Zm10 12h6v6h-6ZM7 9v9h7M10 6h7v9',
alert:'M12 3 2 21h20L12 3Zm0 7v4m0 3v.2'}
function icon(n,w=20){return '<svg aria-hidden="true" width="'+w+'" height="'+w+'" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="'+paths[n]+'"/></svg>'}
$('#find').innerHTML=icon('search')+'<span>Buscar</span><kbd>⌘ K</kbd>'
$('#menu').innerHTML=icon('menu',25)
const pdf='<a class="btn" href="lineamientos-sapt2.pdf" target="_blank" rel="noopener">'+icon('file')+'Ver PDF del BCE</a>'
const sections=[
['lineamientos','bank','Lineamientos BCE','Consulta los plazos, el formato del CSV y las reglas de los 20 campos de la estructura SAPT2.','Consultar lineamientos'],
['manual','book','Manual de usuario','Sigue el proceso en Odoo, desde la carga de logs hasta la revisión y descarga de los reportes.','Abrir manual'],
['tecnica','code','Guía técnica','Entiende cómo el módulo interpreta los logs, vincula consultas y pagos, y valida cada remesa.','Explorar la lógica']]
const quick=[['grid','lineamientos/campos','Consultar los 20 campos del CSV'],['alert','manual/pendientes','Resolver transacciones pendientes'],['file','lineamientos/cabecera','Comprobar el nombre del archivo'],['flow','tecnica/cruce','Entender el cruce de consulta y pago'],['check','manual/cierre','Revisar la lista de cierre mensual'],['book','tecnica/reglas','Revisar las reglas de Transfer Jeis']]
function home(){return `<div class="hero"><div class="wrap"><div>
<div class="eyebrow">Documentación · Odoo 19</div>
<h1>Guía de remesas<br><span>SAPT2</span></h1>
<p class="lead">Cómo preparar, validar y generar el reporte mensual de Transfer Jeis para el Banco Central del Ecuador con RIA Broker.</p>
<div class="actions"><a href="#manual" class="btn primary">${icon('book')}Abrir manual</a>${pdf}</div>
</div><img src="archivo.svg" alt="" width="560" height="380" style="height:auto"></div></div>
<div class="wrap landing"><div class="row"><h2>Explora la documentación</h2></div><div class="cards">${sections.map(([id,ic,title,desc,link])=>`<a href="#${id}" class="card"><div class="ico">${icon(ic,26)}</div><h3>${title}</h3><p>${desc}</p><span class="jump">${link}</span></a>`).join('')}</div></div>
<div class="band"><div class="wrap"><div class="row"><h2>Consultas frecuentes</h2></div><div class="links">${quick.map(([ic,id,t])=>`<a href="#${id}">${icon(ic)}${t}</a>`).join('')}</div></div></div>`}
const fields=[
['Tipo de transacción','Texto · 2','RN para remesa nacional o RI para remesa internacional.','RI','RI','RN'],
['Fecha de transacción','dd/mm/aaaa','Fecha en que el beneficiario recibe la remesa. Verifica el período de cobro.','03/11/2026','04/11/2026','06/11/2026'],
['Fecha de envío','dd/mm/aaaa','Solo para RI. La guía pide que corresponda al período. Revisa los envíos anteriores sin modificar la fecha real.','01/11/2026','04/11/2026',''],
['RUC financiero','13 dígitos','Banco por el que se nacionaliza la remesa internacional. Conserva el cero inicial.','0990005737001','0990005737001',''],
['Tipo de documento del ordenante','Texto · 1','C cédula, R RUC, P pasaporte, X persona jurídica extranjera o A otro documento.','P','C','C'],
['ID del ordenante','Hasta 20','C exige 10 dígitos. R exige 13 terminados en 001. Revisa el criterio interno si falta el documento.','PTEST123','0000000000','0000000000'],
['Nombre del ordenante','Hasta 225','Nombre completo en mayúsculas sin tildes.','ANA EJEMPLO','LUIS PRUEBA','ANA EJEMPLO'],
['Tipo de documento del beneficiario','Texto · 1','Mismo catálogo de tipos. Condición de la tabla del BCE para destino EC.','C','A','C'],
['ID del beneficiario','Hasta 20','Número de la persona que cobra. Para C y R se aplican las mismas longitudes que en el campo 6.','1111111111','DEMO456','1111111111'],
['Nombre del beneficiario','Hasta 225','Nombre completo en mayúsculas sin tildes.','LUIS PRUEBA','ANA EJEMPLO','LUIS PRUEBA'],
['Código de transacción','Hasta 20','Identifica la remesa. El módulo usa la orden o, si falta, su referencia.','REM001','REM002','REM003'],
['País de origen','Texto · 2','Código de la tabla 1. El módulo convierte UK en GB.','ES','EC','EC'],
['País de destino','Texto · 2','Código del país donde se entrega el dinero, según la tabla 1.','EC','ES','EC'],
['Parroquia de origen','6 dígitos','Solo si el origen es EC. Tabla 2, con ceros iniciales.','','090112','090112'],
['Parroquia de destino','6 dígitos','Solo si el destino es EC. Corresponde al lugar de cobro.','090114','','090114'],
['Monto en USD','Numérico · 20.2','Hasta 20 enteros y dos decimales con punto. Sin signos ni separadores de miles.','125.75','80.00','50.00'],
['Medio de pago','Texto · 3','BLL billetes, CHQ cheques, TPC transferencias, TDC crédito, TDD débito o TDP prepago.','BLL','BLL','BLL'],
['Canal de pago','Texto · 3','VTN ventanilla, ATM cajero, POS punto de venta, APP aplicación o PPL plataforma en línea.','VTN','VTN','VTN'],
['RUC de cobro','13 dígitos','Obligatorio en RI recibida en EC. Identifica a la entidad donde cobró el beneficiario. Vacío en los demás casos.','0990005737001','',''],
['Motivo económico','Texto · 1','Código A–J de la tabla 3. Revisa las equivalencias de RIA.','A','F','D']]
const note=(t,s,w=false)=>`<div class="note ${w?'warn':''}"><b>${t}</b>${s}</div>`
const table=(a,b,rows)=>`<table><thead><tr><th>${a}</th><th>${b}</th></tr></thead><tbody>${rows.map(r=>'<tr><td>'+r[0]+'</td><td>'+r[1]+'</td></tr>').join('')}</tbody></table>`
const route=t=>`<div class="example"><strong>RIA Broker</strong> &nbsp; / &nbsp; ${t}</div>`
const pages={
lineamientos:[
['plazo','Plazo y alcance',`<p>El Anexo 6 del BCE, versión 2.0 de octubre de 2026, describe la información mensual de los participantes del Sistema Auxiliar de Pagos que prestan el servicio de remesas.</p>
${note('Hasta el día 10 calendario del mes siguiente','Para el período de noviembre de 2026, la fecha límite indicada en el anexo es el 10 de diciembre de 2026. La obligación se mantiene si no hubo operaciones.')}
<p>El archivo usa codificación UTF-8, una cabecera y una fila por remesa. Separa campos con comas, sin comillas. Conserva la posición de los campos vacíos. Abre el archivo con un editor de texto para comprobar los ceros iniciales.</p>
<div class="actions">${pdf}<a href="#manual/cierre" class="btn">Lista de cierre</a></div><p class="muted">Fuente documental del proyecto · Anexo 6, §§ 2.1 y 2.2, páginas 2–3. Comprueba la versión aplicable al período antes de remitirlo.</p>`],
['cabecera','Nombre y cabecera',`<p>El nombre combina <strong>SAPT2</strong>, periodicidad <strong>M</strong>, RUC de la entidad reportante, primer día del mes en DDMMAAAA y número de filas de detalle. La primera línea reproduce el nombre sin la extensión <code>.csv</code>.</p>
<h3>Calcula el nombre del archivo</h3><p>Ejemplo local con el RUC de Transfer Jeis S.A. <strong>0993262331001</strong>. No incluye la cabecera en el conteo.</p>
<div class="tools"><label>Período<input type="month" id="month" value="2026-11" min="2000-01" max="2100-12"></label><label>Filas de detalle<input id="count" type="number" min="0" max="99999999" value="13"></label></div>
<pre id="filename" aria-live="polite"></pre><button class="btn" id="copy">Copiar cabecera</button>
<p>Si no hubo operaciones, escribe 0. Se entrega solo la cabecera terminada en 0. Primero confirma que se cargaron todos los archivos del mes.</p><p class="muted">Anexo 6, §§ 3.1, 3.2 y 4, páginas 4–5 y 11.</p>`],
['campos','Los 20 campos del CSV',`<p>Elige un recorrido para ver un ejemplo de salida de RIA Broker. Nombres, documentos y órdenes son ficticios. Los RUC corresponden a la configuración del proyecto.</p>
<div class="tools"><select id="kind" aria-label="Recorrido"><option value="3">Internacional recibida</option><option value="4">Internacional enviada</option><option value="5">Nacional</option></select><input type="search" id="filter" placeholder="Buscar campo, número o código" aria-label="Filtrar campos"></div>
<div id="fields"></div><h3>Fila de ejemplo</h3><pre id="sample"></pre><p class="muted">La fila conserva las 20 posiciones aunque filtres la tabla. La palabra «Vacío» representa una posición sin texto.</p>
${note('Lectura de los campos 5 a 10','El cuadro de las páginas 6 y 7 condiciona los datos del ordenante al origen EC y los del beneficiario al destino EC. El ejemplo y las definiciones de la página 9 incluyen personas del exterior. El módulo revisa ambas partes por las observaciones recibidas. Consulta la guía antes de resolver una excepción.',true)}
<p>La guía admite dejar vacía una parroquia desconocida en su descripción de los campos 14 y 15. El módulo pide completarla para el extremo ecuatoriano antes de exportar.</p><p class="muted">Anexo 6, § 3.3, páginas 5–11. <a href="#tecnica/reglas">Ver reglas internas</a></p>`],
['catalogos','Catálogos de referencia',`<p>La tabla 1 identifica países con dos letras. La tabla 2 identifica parroquias con seis dígitos. La tabla 3 define los siguientes motivos económicos.</p>
${table('Código','Motivo de la remesa',['Ayuda familiar','Ahorro personal o familiar','Alimentación','Pago de servicios básicos','Vivienda','Educación','Salud','Pago de préstamos','Inversión o negocios','Compra de activos'].map((s,i)=>[String.fromCharCode(65+i),s]))}
<p>La letra A del campo 5 corresponde a otro documento. En el campo 20 significa ayuda familiar. Se validan de manera independiente.</p><p><a href="lineamientos-sapt2.pdf#page=12" target="_blank" rel="noopener">Ver tablas del Anexo 6, páginas 12–59</a></p>`]],
manual:[
['preparar','Preparar el período',`<p>Ingresa a Odoo 19 con una cuenta del grupo <strong>RIA Broker: usuario de reportes</strong>. Reúne los logs de Zato de todo el mes. Incluye archivos de días contiguos si contienen consultas previas o eventos cerca del cierre.</p>
${route('Configuración')}
<ul><li>En <strong>Agencias y parroquias</strong> comprueba el tipo de operación, el código RIA y la parroquia de seis dígitos.</li><li>En <strong>Motivos económicos</strong> contrasta los textos e identificadores de RIA con la tabla 3.</li><li>Usa <strong>Países SAPT2</strong>, <strong>Parroquias SAPT2</strong> y <strong>Códigos auxiliares SAPT2</strong> para consultar los códigos permitidos.</li></ul>
${note('Protege los datos de las personas','Los archivos contienen PIN, documentos y datos de contacto. Trabaja en Odoo con acceso autorizado. Esta guía no recibe archivos ni se conecta a tu base.')}`],
['importar','Importar y volver a cargar',`${route('Importaciones de log')}
<ol><li>Pulsa <strong>Nuevo</strong> y escribe una descripción que identifique el archivo y su período.</li><li>Adjunta el archivo de texto de Zato o el log de Docker en formato JSON por línea y pulsa <strong>Importar</strong>.</li><li>Comprueba las fechas de la primera y última transacción. Revisa <strong>Nuevas</strong> y <strong>Ya existentes</strong>. El botón <strong>Transacciones</strong> abre el acumulado vinculado al registro.</li></ol>
${table('Acción','Cuándo usarla',[['Reimportar','Vuelve a procesar el adjunto actual. Si no cambió, es normal obtener cero altas.'],['Volver a cargar','Elige una versión ampliada y pulsa Cargar e importar. Si es válida sustituye el adjunto y conserva las operaciones y correcciones anteriores.'],['Nuevo','Usa un registro independiente para conservar otro archivo original.']])}
<p>Después de una recarga, vuelve a validar cada mes afectado. Un log sin operaciones reconocibles se rechaza.</p>`],
['investigar','Investigar una orden',`${route('Transacciones del log')}
<p>Busca por orden, PIN o texto. Abre la fila para leer la petición, el contenido enviado, la respuesta y el estado HTTP. Puedes filtrar por fecha en Ecuador, pagos y envíos. Algunas consultas y cotizaciones carecen de orden o PIN.</p>
<p>Para un cobro, ubica la consulta exitosa y la confirmación exitosa. Compara <code>TransRefID</code> de la consulta con <code>VerifyOrderTransRefID</code> del pago. Si la consulta está en otro archivo, impórtalo y vuelve a validar.</p>
${note('Ejemplo ficticio','La consulta devuelve REF001 y la confirmación utiliza REF001. Si ambas tienen éxito y la orden y el PIN son compatibles, se obtiene un solo detalle SAPT2. El Excel conserva las dos llamadas.')}
<a href="#tecnica/cruce">Consultar el algoritmo de vinculación</a>`],
['validar','Validar el mes',`${route('Generar Excel y CSV')}
<ol><li>Elige mes y año. El asistente propone el mes anterior. Revisa la opción <strong>Incluir envíos en el CSV</strong> según el alcance del período.</li><li>Comprueba el RUC del reportante y los dos RUC bancarios. Si cambia el banco de nacionalización, verifica los respaldos y confirma la excepción.</li><li>Pulsa <strong>Validar SAPT2</strong>. Se actualizan las observaciones sin generar archivos. Revisa el resumen y las órdenes afectadas.</li></ol>
${note('Error y advertencia','Un error bloquea el CSV completo. Una advertencia permite generarlo, pero requiere revisión. Una nueva validación descarta los archivos previos del asistente.',true)}`],
['pendientes','Resolver pendientes',`${route('Pendientes SAPT2')}
<p>La vista inicia con el filtro de errores. Quítalo para ver también las advertencias y filtra el período en <strong>Fecha en Ecuador</strong>. Abre la operación, corrige con respaldo, guarda y vuelve a validar el mes.</p>
${[
['Falta una consulta exitosa','Importa el log que contiene la consulta previa. Revisa referencias, orden y PIN. Una consulta fallida o varias exitosas con la misma referencia requieren investigar el origen.'],
['Campos 5 y 6 · Identificación del ordenante','Verifica el documento y su tipo. Para C son diez dígitos. Clasifica el DNI extranjero con respaldo. No agregues ceros ni asignes X automáticamente. Si se usó el código RIA o el PIN, revisa la excepción antes de presentar.'],
['Campos 4 y 19 · RUC','Revisa los valores del asistente y las excepciones en la transacción. El campo 4 identifica al banco de nacionalización. El 19 corresponde al cobro de una RI recibida en Ecuador.'],
['Campos 14 y 15 · Parroquia','Busca el código de la agencia en Configuración. Verifica tanto el tipo de operación como el lugar real de entrega. Si es una excepción, completa la parroquia en la transacción.'],
['Campo 3 · Fecha de otro mes','Contrasta el comprobante del envío y la fecha local del cobro. Documenta la diferencia y consulta al responsable del reporte. No cambies una fecha real para ocultar el aviso.'],
['Campo 20 · Motivo sin equivalencia','El sistema propone A, ayuda familiar. Si el respaldo indica otra finalidad, registra la equivalencia correcta y valida de nuevo.'],
['No hay operaciones o hay duplicados','Comprueba la cobertura de archivos, el período local y la selección de envíos. El cid evita repetir llamadas y la orden evita reportar varias confirmaciones. Comprueba el resultado antes de declarar cero operaciones.']
].map(([q,a])=>`<details><summary>${q}</summary><p>${a}</p></details>`).join('')}`],
['exportar','Generar Excel y CSV',`<p>Regresa a <strong>Generar Excel y CSV</strong> y pulsa <strong>Generar archivos</strong>. Odoo repite los controles y ofrece las descargas en la misma ventana. Si quedan errores, descarga el Excel para investigar.</p>
<h3>Transacciones_RIA_AAAA_MM.xlsx</h3>
${table('Pestaña','Contenido',[['Todas','Llamadas reconocidas del mes, incluidas las fallidas.'],['Exitosas','Llamadas con resultado satisfactorio, incluidas consultas y cotizaciones.'],['Pagos exitosos','Confirmaciones de pago exitosas.'],['Envíos exitosos','Confirmaciones de envío exitosas.']])}
<p>Concilia el CSV con las confirmaciones por número de orden. Las consultas exitosas no añaden remesas. Verifica el monto del campo 16, el conteo y la cabecera en un editor de texto antes de entregar. El módulo no envía archivos al BCE.</p>`],
['cierre','Lista de cierre mensual',`<p>Marca los controles del período en este navegador. El progreso es local y no modifica Odoo.</p><div class="tools"><label>Mes de revisión<input id="period" type="month"></label><button class="btn" id="reset">Reiniciar lista</button></div><div id="checks"></div>`]],
tecnica:[
['arquitectura','Arquitectura y modelos',`<p><code>mgv_ria_broker</code> versión 19.0.1.7.0 es un módulo de Odoo 19 con dependencia de <code>base</code>. Procesa archivos cargados por el operador y genera el Excel en memoria con XlsxWriter.</p>
${table('Modelo','Responsabilidad',[['ria.broker.log','Adjunto, estado, rango de fechas y recuentos de importación.'],['ria.broker.transaction','Una fila por cid, datos del negocio, texto del log y resultados de la última validación.'],['ria.broker.agency','Parroquia por tipo y código de agencia.'],['ria.broker.reason','Equivalencias entre el motivo RIA y la tabla 3.'],['ria.broker.country / parish / option','Maestros de países, parroquias y opciones de solo lectura.'],['ria.broker.export / reload','Asistentes temporales para el reporte mensual y el reemplazo del adjunto.']])}
<p>El grupo de reportes controla el acceso. El texto se muestra sin las líneas de cabeceras y se ocultan las líneas donde se detectan credenciales. El resto puede incluir datos personales. El diseño corresponde a un solo reportante.</p>`],
['parser','Del log a la transacción',`<p><code>tools/broker_log_parser.py</code> extrae la propiedad log de Docker, elimina códigos ANSI, une continuaciones y agrupa los mensajes por hilo. Cada entrada REST abre una petición y el cierre usa el mismo cid. Solo se clasifican las operaciones reconocidas de PayOrders y SendOrders.</p>
${table('Operaciones','Condición de negocio',[['pay_lookup, pay_confirm, pay_cancel','Código ResponseCode 1000 en consulta, pago o anulación.'],['send_quote','Respuesta de cotización con contenido.'],['send_draft','Validación Passed igual a true.'],['send_confirm','Código NotificationCode 1000.']])}
<p>En todos los casos se exige HTTP 2xx sin errores de negocio. La restricción única sobre <code>cid</code> evita duplicados. Al reimportar, un código de cliente inequívoco puede completar un valor ausente. El módulo conserva las correcciones existentes.</p>`],
['cruce','Cruce de consulta y pago',`<p>El mes se define por la fecha local del pago, en UTC−5. Una llamada del 1 de diciembre a las 04:59:59 UTC todavía pertenece a noviembre. La búsqueda de consultas abarca también otros archivos y meses.</p>
<div class="tools"><label>Simular un caso<select id="scenario"><option>Ambas operaciones exitosas</option><option>Consulta fallida</option><option>Pago fallido</option><option>PIN diferente</option><option>Dos consultas con la misma referencia</option></select></label></div><div id="trace" aria-live="polite"></div>
${table('Fuente','Aporte al detalle',[['Consulta','Orden, fecha de envío, origen, nombre e identificación del ordenante, nombre del beneficiario y motivo.'],['Pago','Fecha de cobro, importe, agencia, identificación del beneficiario y referencia de verificación.']])}
<p>El sistema completa valores ausentes y respeta correcciones del pago. Si ambos registros informan orden o PIN, deben coincidir. El CSV conserva la primera confirmación de cada tipo por orden y advierte repeticiones. En una remesa nacional se usa la fecha del pago y se buscan las agencias de ambos extremos.</p>`],
['reglas','Reglas internas de Transfer Jeis',`${note('Criterios operativos','Estas decisiones describen la configuración del módulo. La validación de Odoo no acredita que el BCE acepte cada sustitución.',true)}
${table('Dato','Comportamiento de la versión 19.0.1.7.0',[['Reportante','0993262331001 en cabecera y nombre.'],['Banco','0990005737001 para nacionalización y cobro cuando corresponda. Las excepciones por transacción prevalecen.'],['Documento del ordenante','Primero se conserva el documento real. Si falta, se usa RiaCustID con tipo A. Solo en pagos sin ambos datos se toma el PIN del pago o su consulta con tipo A. Las sustituciones generan advertencia y no alteran el documento original.'],['DNI extranjero','Si existe el número sin clasificación válida, se exige revisión. X se reserva para personas jurídicas extranjeras.'],['Motivo','Se normaliza el texto o ID. Sin equivalencia se usa A (ayuda familiar) y se advierte al operador.'],['Medio y canal','El generador escribe BLL y VTN. Antes de informar otra modalidad hay que revisar esta regla.'],['País y parroquia','UK se normaliza a GB. Se verifica la parroquia de cada extremo EC. Una coincidencia de agencia sin ceros iniciales genera advertencia.']])}
<p>Si falta un identificador utilizable, la validación bloquea el archivo. El PIN identifica una operación y su uso alternativo requiere revisión expresa antes de presentar.</p>`],
['fuentes','Código, catálogos y pruebas',`<p>Las tablas auxiliares PSAP del 15 de julio de 2025 se cruzaron con el Anexo 6. Se conservan 248 códigos de país, 1.251 parroquias y 26 opciones. Las 129 agencias del cruce SAPL1 BP se cargan para pago y envío sin sustituir configuraciones existentes.</p>
${table('Archivo','Punto de revisión',[['models/ria_broker_log.py','action_import procesa el adjunto y vincula peticiones nuevas.'],['models/ria_broker_transaction.py','_payment_lookups y _resolve_pending_lookups recuperan consultas asociadas.'],['wizard/ria_broker_export.py','_report selecciona el período, ejecuta validaciones y prepara descargas.'],['tools/sapt2.py','build_sapt2 valida, consolida y codifica los registros en UTF-8 con fin de línea CRLF.'],['tools/xlsx_report.py','build_xlsx prepara las cuatro pestañas.'],['tests/test_broker.py','Pruebas de reimportación, cruces, controles, sustituciones y exportación.']])}
<h3>Pruebas en una base desechable</h3><p>Usa un entorno de Odoo 19 con XlsxWriter y openpyxl, y una configuración que incluya el directorio addons. Reemplaza las rutas de ejemplo y usa un nombre de base nuevo.</p>
<pre>python /ruta/odoo-bin -c /ruta/sapt2.conf -d prueba_sapt2_nueva -i mgv_ria_broker --without-demo --test-tags=/mgv_ria_broker --stop-after-init</pre>
<p>Comprueba que se ejecutaron pruebas y revisa errores y advertencias. Las especificaciones de comportamiento se mantienen en <code>openspec/changes</code>.</p>`]]
}
const norm=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().trim()
const checkItems=['Confirmé la cobertura de los logs y el corte en hora de Ecuador.','Verifiqué el reportante, el banco y las excepciones por orden.','Comprobé los pares de consulta y pago exitosos.','Revisé documentos, códigos RIA y cualquier uso del PIN.','Comprobé parroquias, fechas, medios, canales y motivos.','Volví a validar y resolví los errores. Revisé las advertencias.','Concilié remesas únicas e importes con el Excel.','Verifiqué cabecera, conteo, UTF-8 y las 20 posiciones del detalle.','Guardé los respaldos en una ubicación autorizada y confirmé el plazo de entrega.']
function rules(){
 const show=()=>{
 const i=Number($('#kind').value),v=norm($('#filter').value)
 const rows=fields.map((f,j)=>[j+1,...f]).filter(([n,...f])=>!v||(/^\d+$/.test(v)?n===+v:norm(f.join(' ')).includes(v)))
 $('#fields').innerHTML=rows.length?`<table><thead><tr><th>N.º</th><th>Campo</th><th>Regla y ejemplo</th></tr></thead><tbody>${rows.map(([n,...f])=>`<tr><td>${n}</td><td>${f[0]}<small>${f[1]}</small></td><td>${f[2]}<small>${f[i]?'<code>'+f[i]+'</code>':'Vacío'}</small></td></tr>`).join('')}</tbody></table>`:'<p>No se encontraron campos. Prueba con otro término.</p>'
 $('#sample').textContent=fields.map(f=>f[i]).join(',')
 }
 $('#kind').onchange=$('#filter').oninput=show;show()
 const calc=()=>{
 let [year,month]=$('#month').value.split('-'),n=$('#count').valueAsNumber
 let valid=month&&$('#month').validity.valid&&Number.isInteger(n)&&n>=0&&n<=99999999
 let h='SAPT2M099326233100101'+month+year+n
 $('#filename').textContent=valid?h+'.csv\n'+h:'Selecciona un período válido y entre 0 y 99.999.999 filas enteras.'
 $('#copy').disabled=!valid;$('#copy').textContent='Copiar cabecera'
 $('#copy').onclick=async()=>{try{await navigator.clipboard.writeText(h);$('#copy').textContent='Cabecera copiada'}catch{$('#copy').textContent='Selecciona la segunda línea para copiarla'}}
 }
 $('#month').oninput=$('#count').oninput=calc;calc()
}
const memory={}
function manual(){
 const date=new Date();date.setDate(1);date.setMonth(date.getMonth()-1)
 $('#period').value=date.getFullYear()+'-'+String(date.getMonth()+1).padStart(2,'0')
 function load(){
 const key='sapt2-check-'+$('#period').value
 let state=memory[key]||[]
 try{state=JSON.parse(localStorage.getItem(key)||'null')||state}catch{}
 $('#checks').innerHTML='<strong id="done"></strong><progress max="'+checkItems.length+'"></progress>'+checkItems.map((t,i)=>'<label class="check"><input type="checkbox" '+(state[i]?'checked':'')+'>'+t+'</label>').join('')
 function refresh(){
 let values=all('.check input').map(e=>e.checked),total=values.filter(Boolean).length
 $('#done').textContent=total+' de '+values.length+' controles completados'
 $('progress').value=total;memory[key]=values;try{localStorage.setItem(key,JSON.stringify(values))}catch{}
 }
 $('#checks').onchange=refresh
 $('#reset').onclick=()=>{all('.check input').forEach(e=>e.checked=false);refresh()}
 refresh()
 }
 $('#period').onchange=load;load()
}
function technical(){
 $('#scenario').onchange=()=>{
 const i=$('#scenario').selectedIndex
 $('#trace').innerHTML='<pre>Consulta   REF001   PIN 001234   '+(i===1?'Rechazada':i===4?'2 exitosas':'Exitosa')+'\nPago       REF001   PIN '+(i===3?'009999':'001234')+'   '+(i===2?'Rechazado':'Exitoso')+'</pre>'+note(['Vinculación válida','CSV bloqueado','Pago excluido','CSV bloqueado','CSV bloqueado'][i],['Un detalle en el mes del pago, sujeto a los demás controles.','El pago no tiene una consulta exitosa asociada.','La consulta por sí sola no genera detalle.','El PIN de la consulta difiere del PIN del pago.','La referencia no identifica una consulta única.'][i],i!==0)
 };$('#scenario').onchange()
}
function doc(page){
 const [id,ic,t,d]=sections.find(s=>s[0]===page)
 return `<div class="wrap doc"><aside class="side"><b>En esta página</b>${pages[page].map(([k,name])=>`<a href="#${page}/${k}">${name}</a>`).join('')}<button id="print">${icon('print',17)} Imprimir sección</button></aside>
 <article><div class="eyebrow">RIA Broker / Odoo 19</div><h1>${t}</h1><p class="lead">${d}</p>
 ${pages[page].map(([key,title,html])=>`<section id="${key}"><h2>${title}</h2>${html}</section>`).join('')}
 <div class="next row"><a href="#inicio">Volver al inicio</a>${pdf}</div></article></div>`
}
const nav=$('#nav'),menu=$('#menu'),dialog=$('#search'),input=$('#search input')
function toggle(open){nav.classList.toggle('open',open);menu.setAttribute('aria-expanded',open)}
menu.onclick=()=>toggle(!nav.classList.contains('open'))
let current=''
function render(){
 let [page,anchor]=location.hash.slice(1).split('/')
 if(!Object.hasOwn(pages,page))page='inicio'
 toggle(false)
 all('nav a').forEach(a=>{a.classList.toggle('sel',a.hash==='#'+page);if(a.classList.contains('sel'))a.setAttribute('aria-current','page');else a.removeAttribute('aria-current')})
 if(page!==current){
 current=page;$('#main').innerHTML=page==='inicio'?home():doc(page)
 document.title=($('h1').innerText.replace(/\n/g,' '))+' · RIA Broker'
 if(page!=='inicio'){$('#print').onclick=()=>window.print();({lineamientos:rules,manual,tecnica:technical})[page]()}
 }
 const target=anchor&&document.getElementById(anchor)
 if(target&&target.tagName==='SECTION')target.scrollIntoView();else window.scrollTo(0,0)
 highlight()
}
function highlight(){
 const a=all('article section').filter(s=>s.getBoundingClientRect().top<=130).pop()||$('article section')
 if(a)all('.side a').forEach(x=>x.classList.toggle('sel',x.hash.endsWith('/'+a.id)))
}
window.addEventListener('scroll',highlight,{passive:true})
window.addEventListener('hashchange',render)
document.addEventListener('click',e=>{const link=e.target.closest('a');if(link?.hash&&link.hash===location.hash){e.preventDefault();render()}})
const index=[]
sections.forEach(([p,,t])=>pages[p].forEach(([id,label,html])=>{
 let div=document.createElement('div');div.innerHTML=html
 index.push([p+'/'+id,t,label,norm(t+' '+label+' '+div.textContent+(id==='cierre'?checkItems.join(' '):''))])
}))
fields.forEach(([label,format,desc],i)=>index.push(['lineamientos/campos','Campo '+(i+1),label,norm('campo '+(i+1)+' '+label+' '+format+' '+desc),i+1]))
function results(){
 const q=norm(input.value)
 const matches=index.filter(x=>q.split(' ').every(w=>x[3].includes(w))).sort((a,b)=>Number(norm(b[1]+' '+b[2]).includes(q))-Number(norm(a[1]+' '+a[2]).includes(q)))
 $('#results').innerHTML=matches.map(([href,t,label,,n])=>`<a href="#${href}" data-field="${n||''}"><small>${t}</small>${label}</a>`).join('')||'<p>Sin resultados. Prueba «orden», «PIN» o «parroquia».</p>'
 $('#results').scrollTop=0
}
$('#results').onclick=e=>{
 const a=e.target.closest('a');if(!a)return
 e.preventDefault();dialog.close();location.hash=a.hash;render()
 if($('#filter')){$('#filter').value=a.dataset.field;$('#filter').oninput()}
}
function openSearch(){input.value='';results();dialog.showModal();input.focus()}
$('#find').onclick=openSearch;input.oninput=results
$('#close').onclick=()=>dialog.close()
dialog.onclick=e=>{if(e.target===dialog)dialog.close()}
document.onkeydown=e=>{if((e.metaKey||e.ctrlKey)&&e.key.toLowerCase()==='k'){e.preventDefault();openSearch()}if(e.key==='Escape')toggle(false);if(e.key==='Enter'&&document.activeElement===input)$('#results a')?.click()}
window.onbeforeprint=()=>all('details:not([open])').forEach(d=>{d.dataset.print='1';d.open=true})
window.onafterprint=()=>all('[data-print]').forEach(d=>{d.open=false;delete d.dataset.print})
render()
