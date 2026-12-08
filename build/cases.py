#!/usr/bin/env python3
"""Use-case pages for OdooClaw (EN + ES).

One index and seven cases, each with the problem, how it works, what changes,
what does not change and the short video. Copy is written for search: the H1
and the description carry the query the page should answer.
"""

REPO = "https://github.com/nicolasramos/odooclaw"

# slug, number, video, poster, duration
CASES = [
    dict(slug="inbox", n=1, video="inbox.mp4", poster="inbox.jpg", duration="51 s",
         cat=dict(en="Inbox and email", es="Bandeja y correo"),
         title=dict(
             en="Sort Gmail and Outlook into Odoo, automatically",
             es="Ordena Gmail y Outlook y llévalos a Odoo"),
         desc=dict(
             en="Classify, tag and archive your inbox, and turn the invoice inside an email into an Odoo document. Connector required.",
             es="Clasifica, etiqueta y archiva la bandeja, y convierte la factura de un correo en un documento de Odoo. Requiere conector."),
         lead=dict(
             en="Two hundred emails, three of them real. The morning is spent finding those three. OdooClaw reads the mailbox, sorts it and leaves the documents where they belong.",
             es="Doscientos correos, tres de verdad. La mañana se va en encontrar esos tres. OdooClaw lee el buzón, lo ordena y deja los documentos donde toca."),
         problem=dict(
             en=["A shared inbox is not a to-do list. It is a pile where a supplier invoice, a customer asking for Friday and a broken fridge all look the same.",
                 "Sorting it by hand costs the first hour of every day, and the invoice that arrives at 18:40 waits until tomorrow."],
             es=["Un buzón compartido no es una lista de tareas. Es un montón donde una factura de proveedor, un cliente que pide para el viernes y una cámara rota se parecen demasiado.",
                 "Ordenarlo a mano cuesta la primera hora de cada día, y la factura que llega a las 18:40 espera a mañana."]),
         how=dict(
             en=[("Connect, do not migrate.", "OdooClaw talks to the mailbox through an MCP server or a mail skill (IMAP/SMTP). Gmail and Outlook need their authorisation. The mail stays where it is."),
                 ("Classify by type.", "Supplier, customer, incident, internal, noise. Tags and folders follow your rules, not a black box."),
                 ("Draft what repeats.", "The ten answers you write every week arrive already written, linked to the thread, for you to read and send."),
                 ("Turn mail into records.", "When an email carries an invoice, the Odoo tools create the draft bill with the permissions of the person who asked.")],
             es=[("Conectar, no migrar.", "OdooClaw habla con el buzón mediante un servidor MCP o una skill de correo (IMAP/SMTP). Gmail y Outlook necesitan su autorización. El correo no se mueve de donde está."),
                 ("Clasificar por tipo.", "Proveedor, cliente, incidencia, interno, ruido. Las etiquetas y carpetas siguen tus reglas, no una caja negra."),
                 ("Redactar lo que se repite.", "Las diez respuestas que escribes cada semana llegan ya escritas, enlazadas al hilo, para que las leas y las envíes."),
                 ("Convertir correo en registros.", "Cuando un correo trae una factura, las herramientas de Odoo crean el borrador con los permisos de quien lo pidió.")]),
         change=dict(
             en=[("200 → 13", "emails left after sorting"), ("3", "decisions to make"), ("0", "documents retyped")],
             es=[("200 → 13", "correos tras ordenar"), ("3", "decisiones que tomar"), ("0", "documentos tecleados")]),
         limits=dict(
             en=["The mail connector is not on by default: it is installed as an MCP server or a skill. Odoo's side is native.",
                 "Revoking the authorisation stops the reading. The mailbox is still yours."],
             es=["El conector de correo no viene activado: se instala como servidor MCP o skill. El lado de Odoo sí es nativo.",
                 "Retirar la autorización detiene la lectura. El buzón sigue siendo tuyo."]),
         requires=dict(en="A mailbox with IMAP access and the mail connector installed.",
                       es="Un buzón con acceso IMAP y el conector de correo instalado.")),

    dict(slug="invoices", n=2, video="invoices.mp4", poster="invoices.jpg", duration="47 s",
         cat=dict(en="Finance", es="Finanzas"),
         title=dict(
             en="Supplier invoices: from PDF to a draft bill in Odoo",
             es="Facturas de proveedor: del PDF al asiento en borrador"),
         desc=dict(
             en="Read a supplier invoice from an email attachment, check duplicates and create the draft bill with Odoo deciding taxes.",
             es="Lee la factura de proveedor del adjunto, comprueba duplicados y crea el borrador con Odoo decidiendo impuestos."),
         lead=dict(
             en="Four hundred invoices a month. Each one has to be opened, read, typed and checked. OdooClaw reads the PDF, checks it against what you already have and leaves it ready.",
             es="Cuatrocientas facturas al mes. Cada una hay que abrirla, leerla, teclearla y comprobarla. OdooClaw lee el PDF, la cruza con lo que ya tienes y la deja lista."),
         problem=dict(
             en=["The sector puts the cost of processing one invoice between 9 and 16 euros, and the cycle at 8.2 days from arrival to posting.",
                 "Most of that time is not thinking. It is copying numbers from a PDF into a form."],
             es=["El sector sitúa el coste de procesar una factura entre 9 y 16 euros, y el ciclo en 8,2 días desde que llega hasta que se contabiliza.",
                 "La mayor parte de ese tiempo no es pensar. Es copiar números de un PDF a un formulario."]),
         how=dict(
             en=[("Text first, OCR when needed.", "The text layer of the PDF is read first. Vision only enters when the document is an image."),
                 ("Four layers.", "Vision, deterministic fiscal parsing, header matching and arithmetic validation. The tax and the fiscal position are decided by Odoo with configurable rules, never by the model."),
                 ("Duplicates and mismatches.", "Before creating anything it checks number, supplier, amount and date. If it does not match the purchase order or the receipt, it tells you where."),
                 ("Review instead of invention.", "When it is not sure, the invoice goes to a review queue with the reason. No invented amounts.")],
             es=[("Texto primero, OCR cuando hace falta.", "Se lee primero la capa de texto del PDF. La visión solo entra cuando el documento es una imagen."),
                 ("Cuatro capas.", "Visión, parseo fiscal determinista, cabecera y validación aritmética. El impuesto y la posición fiscal los decide Odoo con reglas configurables, nunca el modelo."),
                 ("Duplicados y descuadres.", "Antes de crear nada comprueba número, proveedor, importe y fecha. Si no cuadra con el pedido o el albarán, te dice dónde."),
                 ("Revisión en vez de invención.", "Cuando no está segura, la factura va a una cola de revisión con el motivo. Sin importes inventados.")]),
         change=dict(
             en=[("40 s", "per invoice"), ("0", "duplicates created"), ("1", "queue for the doubtful ones")],
             es=[("40 s", "por factura"), ("0", "duplicados creados"), ("1", "cola para las dudosas")]),
         limits=dict(
             en=["OCR quality depends on the model you install. With ours it is tuned; with another one it drops, and that is why failures go to review.",
                 "The bill is created in draft. Posting it is still your decision."],
             es=["La calidad del OCR depende del modelo que instales. Con los nuestros va fino; con otro baja, y por eso los fallos van a revisión.",
                 "La factura se crea en borrador. Publicarla sigue siendo tu decisión."]),
         requires=dict(en="Odoo 16, 17 or 18, and a model for the OCR layer.",
                       es="Odoo 16, 17 o 18, y un modelo para la capa de OCR.")),

    dict(slug="orders", n=3, video="orders.mp4", poster="orders.jpg", duration="41 s",
         cat=dict(en="Sales", es="Ventas"),
         title=dict(
             en="Excel spreadsheets and WhatsApp messages into Odoo sales orders",
             es="Pedidos de Excel y WhatsApp convertidos en pedidos de Odoo"),
         desc=dict(
             en="Validate an Excel of orders line by line, reject the bad rows with a reason, and turn a WhatsApp message into a sales order.",
             es="Valida un Excel de pedidos línea a línea, rechaza las filas malas con motivo y convierte un WhatsApp en pedido de venta."),
         lead=dict(
             en="Twenty orders in a spreadsheet on Monday morning, and a WhatsApp at 21:40 that ends up on a piece of paper. Both should land in the same place.",
             es="Veinte pedidos en un Excel un lunes por la mañana, y un WhatsApp a las 21:40 que acaba en un papel. Los dos deberían acabar en el mismo sitio."),
         problem=dict(
             en=["Typing orders by hand is slow and wrong: a mistyped customer name is a delivery to the wrong address.",
                 "The WhatsApp order is worse, because it never becomes a record at all."],
             es=["Teclear pedidos a mano es lento y falla: un cliente mal escrito es una entrega a la dirección equivocada.",
                 "El pedido de WhatsApp es peor, porque directamente no llega a ser un registro."]),
         how=dict(
             en=[("Read the file.", "Each row is checked against real customers, products and quantities in Odoo."),
                 ("Reject with a reason.", "Rows that do not match are not created. They come back with the exact reason."),
                 ("Take the channel.", "WhatsApp enters through the runtime channel adapter, not through Odoo's API. Turning it on requires a Meta API account; the spreadsheet requires nothing."),
                 ("Create with permissions.", "Orders are created with the MCP tools and the permissions of the salesperson who asked.")],
             es=[("Leer el fichero.", "Cada fila se comprueba contra clientes, productos y cantidades reales de Odoo."),
                 ("Rechazar con motivo.", "Las filas que no cuadran no se crean. Vuelven con el motivo exacto."),
                 ("Aceptar el canal.", "WhatsApp entra por el adaptador de canal del motor, no por la API de Odoo. Encenderlo exige alta en la API de Meta; el Excel no exige nada."),
                 ("Crear con permisos.", "Los pedidos se crean con las herramientas MCP y los permisos del comercial que lo pidió.")]),
         change=dict(
             en=[("20 → 18", "orders created"), ("2", "rejected with a reason"), ("21:40", "the WhatsApp one, with its number")],
             es=[("20 → 18", "pedidos creados"), ("2", "rechazados con motivo"), ("21:40", "el de WhatsApp, con su número")]),
         limits=dict(
             en=["Nothing is created blind: if the customer or the product does not exist, it is rejected.",
                 "The WhatsApp channel lives in the repository, but it is not enabled without Meta's credentials."],
             es=["Nada se crea a ciegas: si el cliente o el producto no existe, se rechaza.",
                 "El canal de WhatsApp está en el repositorio, pero no se enciende sin las credenciales de Meta."]),
         requires=dict(en="The spreadsheet, and a Meta API account if you want WhatsApp.",
                       es="El Excel, y una cuenta de la API de Meta si quieres WhatsApp.")),

    dict(slug="cash", n=4, video="cash.mp4", poster="cash.jpg", duration="38 s",
         cat=dict(en="Accounting", es="Contabilidad"),
         title=dict(
             en="Bank reconciliation without the Monday backlog in Odoo",
             es="Conciliación bancaria sin el atraso del lunes en Odoo"),
         desc=dict(
             en="Match a bank statement against Odoo entries, reconcile what is clear and leave the doubtful lines with a proposal.",
             es="Casa el extracto del banco con los apuntes de Odoo, concilia lo claro y deja las dudosas con propuesta."),
         lead=dict(
             en="Two hundred movements every Monday. Somebody has to match each payment with its invoice, and when one does not fit, the afternoon goes into finding it.",
             es="Doscientos movimientos cada lunes. Alguien tiene que casar cada cobro con su factura, y cuando uno no cuadra la tarde se va en buscarlo."),
         problem=dict(
             en=["Manual reconciliation takes between 20 and 50 hours a month in a mid-sized finance team.",
                 "The worst part is not the volume. It is the one line that does not match and stops the close."],
             es=["La conciliación manual consume entre 20 y 50 horas al mes en un equipo financiero mediano.",
                 "Lo peor no es el volumen. Es la línea que no cuadra y para el cierre."]),
         how=dict(
             en=[("Read what is open.", "The statement lines that are still unreconciled are read from Odoo."),
                 ("Find candidates.", "Open entries are matched by amount, date and counterpart, with a confidence score."),
                 ("Reconcile only what is clear.", "Above the threshold, the line is reconciled. Below it, it stays."),
                 ("Give the short list.", "The doubtful ones arrive with a proposal, and the notice reaches you on the channel you configured.")],
             es=[("Leer lo abierto.", "Se leen de Odoo las líneas del extracto que siguen sin conciliar."),
                 ("Buscar candidatos.", "Se cruzan los apuntes abiertos por importe, fecha y contrapartida, con una puntuación de confianza."),
                 ("Conciliar solo lo claro.", "Por encima del umbral, la línea se concilia. Por debajo, se queda."),
                 ("Dar la lista corta.", "Las dudosas llegan con propuesta, y el aviso te alcanza por el canal que tengas configurado.")]),
         change=dict(
             en=[("163 / 200", "lines reconciled alone"), ("37", "left for review"), ("2", "pending items at close")],
             es=[("163 / 200", "líneas conciliadas solas"), ("37", "para revisar"), ("2", "pendientes al cerrar")]),
         limits=dict(
             en=["Reconciliation is Odoo's. The agent proposes and executes with your permissions; it does not invent matches.",
                 "Doubtful lines are never touched without you looking at them."],
             es=["La conciliación es la de Odoo. El agente propone y ejecuta con tus permisos; no inventa casamientos.",
                 "Las dudosas no se tocan sin que las mires."]),
         requires=dict(en="A bank statement imported into Odoo.",
                       es="Un extracto de banco importado en Odoo.")),

    dict(slug="stock", n=5, video="stock.mp4", poster="stock.jpg", duration="36 s",
         cat=dict(en="Purchasing and stock", es="Compras y almacén"),
         title=dict(
             en="Replenishment suggestions from real stock movements",
             es="Propuestas de reposición con movimientos reales"),
         desc=dict(
             en="Read reordering rules and outgoing moves, forecast each product and propose what to buy, what to wait on and what to skip.",
             es="Lee reglas de reposición y salidas, calcula la previsión y propone qué comprar, qué esperar y qué no."),
         lead=dict(
             en="Either you run out of stock or you are left with half a warehouse. The middle is rare, and you usually find out when the customer asks.",
             es="O te quedas sin stock o te sobra medio almacén. Lo de en medio es raro, y normalmente te enteras cuando el cliente pregunta."),
         problem=dict(
             en=["Stockouts cost between 4% and 8% of annual sales in retail, and overstock ties up the cash you need for everything else.",
                 "Buying by habit is cheap until it is not."],
             es=["Las roturas de stock cuestan entre el 4% y el 8% de la venta anual en retail, y el sobrestock inmoviliza el efectivo que necesitas para lo demás.",
                 "Comprar por costumbre sale barato hasta que deja de salir barato."]),
         how=dict(
             en=[("Use your rules.", "The reordering rules already configured in Odoo are the starting point, not a replacement."),
                 ("Look at real output.", "Outgoing moves from recent months, current stock and reservations feed the forecast."),
                 ("Three decisions.", "Buy 40, do not buy, wait. One line per product, with the reason."),
                 ("You approve.", "The purchase order is created only when you say yes, and lot traceability tells you which deliveries a bad batch reached.")],
             es=[("Usar tus reglas.", "Las reglas de reposición que ya tienes en Odoo son el punto de partida, no un reemplazo."),
                 ("Mirar la salida real.", "Los movimientos de salida de los últimos meses, el stock actual y las reservas alimentan la previsión."),
                 ("Tres decisiones.", "Comprar 40, no comprar, esperar. Una línea por producto, con el motivo."),
                 ("Tú apruebas.", "El pedido de compra se crea solo cuando dices que sí, y la trazabilidad de lote dice a qué entregas llegó un lote malo.")]),
         change=dict(
             en=[("12", "references with a decision"), ("40", "units proposed"), ("2 s", "to trace a bad batch")],
             es=[("12", "referencias con decisión"), ("40", "unidades propuestas"), ("2 s", "para trazar un lote malo")]),
         limits=dict(
             en=["Nothing is bought on its own: the proposal waits for your approval.",
                 "If your stock data is wrong, the proposal will be wrong. Clean data first."],
             es=["Nada se compra solo: la propuesta espera tu aprobación.",
                 "Si tu dato de stock está mal, la propuesta estará mal. Primero se limpia el dato."]),
         requires=dict(en="Reordering rules and stock moves in Odoo.",
                       es="Reglas de reposición y movimientos de stock en Odoo.")),

    dict(slug="whatsapp", n=6, video="whatsapp.mp4", poster="whatsapp.jpg", duration="40 s",
         cat=dict(en="Customer support", es="Atención al cliente"),
         title=dict(
             en="WhatsApp support at 23:04, answered at 23:05",
             es="Soporte por WhatsApp a las 23:04, respondido a las 23:05"),
         desc=dict(
             en="A WhatsApp message becomes a helpdesk ticket, a knowledge base search and a draft reply, with voice notes transcribed.",
             es="Un WhatsApp se convierte en ticket, búsqueda en la base de conocimiento y borrador de respuesta, con notas de voz transcritas."),
         lead=dict(
             en="The customer writes at 23:04. Before, that message waited on somebody's phone until nine. Now it becomes a ticket, a search and a draft reply.",
             es="El cliente escribe a las 23:04. Antes, ese mensaje esperaba en el móvil de alguien hasta las nueve. Ahora se convierte en ticket, búsqueda y borrador."),
         problem=dict(
             en=["Customers expect an answer in hours, and 62% of companies do not answer an email at all.",
                 "WhatsApp makes it worse: it is the channel customers use, and the one that lives on a personal phone."],
             es=["El cliente espera respuesta en horas, y el 62% de las empresas no contesta un correo.",
                 "WhatsApp lo empeora: es el canal que usa el cliente y el que vive en un móvil personal."]),
         how=dict(
             en=[("WhatsApp in, ticket out.", "The message enters through the channel adapter (Meta API required) and creates the helpdesk ticket with the customer's text."),
                 ("Search before answering.", "The knowledge base is queried and the draft reply is linked to the ticket, ready to review."),
                 ("Voice notes.", "A voice note is transcribed locally with Whisper, so the audio becomes text without sending it anywhere."),
                 ("Escalate with a reason.", "When it does not know, it does not invent: it hands the case to a person with the reason written down.")],
             es=[("Entra WhatsApp, sale ticket.", "El mensaje entra por el adaptador de canal (requiere API de Meta) y crea el ticket de helpdesk con el texto del cliente."),
                 ("Buscar antes de contestar.", "Se consulta la base de conocimiento y el borrador de respuesta queda enlazado al ticket, listo para revisar."),
                 ("Notas de voz.", "La nota de voz se transcribe en local con Whisper, así el audio se vuelve texto sin salir de tu servidor."),
                 ("Escalar con motivo.", "Cuando no lo sabe, no lo inventa: se lo pasa a una persona con el motivo escrito.")]),
         change=dict(
             en=[("1 min", "from message to reply"), ("3 / 3", "questions answered"), ("0", "audio sent to a cloud")],
             es=[("1 min", "del mensaje a la respuesta"), ("3 / 3", "preguntas contestadas"), ("0", "audios enviados a la nube")]),
         limits=dict(
             en=["The WhatsApp channel exists and works, but it is not enabled without a Meta API account.",
                 "The draft is a draft: sending it is a person's decision."],
             es=["El canal de WhatsApp existe y funciona, pero no se enciende sin una cuenta de la API de Meta.",
                 "El borrador es un borrador: enviarlo lo decide una persona."]),
         requires=dict(en="A Meta API account for WhatsApp, or a Telegram bot, or Odoo Discuss (built in).",
                       es="Una cuenta de la API de Meta para WhatsApp, o un bot de Telegram, o el chat de Odoo (de serie).")),

    dict(slug="evolution", n=7, video="evolution.mp4", poster="evolution.jpg", duration="40 s",
         cat=dict(en="OdooClaw Evolution", es="OdooClaw Evolution"),
         title=dict(
             en="Change Odoo from the chat, with a diff and an undo",
             es="Cambia Odoo desde el chat, con diff y vuelta atrás"),
         desc=dict(
             en="Ask for a field or a view in the chatter. OdooClaw Evolution proposes a change in a ledger, shows the diff and applies it with rollback.",
             es="Pide un campo o una vista en el chatter. OdooClaw Evolution propone el cambio en un registro, enseña el diff y lo aplica con vuelta atrás."),
         lead=dict(
             en="A new field on the order form. The usual answer is a budget, three weeks and a deployment. Here it is a sentence, a diff and an undo.",
             es="Un campo nuevo en el pedido. La respuesta habitual es presupuesto, tres semanas y un despliegue. Aquí es una frase, un diff y una vuelta atrás."),
         problem=dict(
             en=["Every small change to Odoo goes through the same queue as a big one: branch, pull request, deployment, ticket.",
                 "So most small changes never happen, and the team works around the ERP instead of with it."],
             es=["Cada cambio pequeño en Odoo pasa por la misma cola que uno grande: rama, PR, despliegue, ticket.",
                 "Así que la mayoría de los cambios pequeños no ocurren, y el equipo trabaja rodeando el ERP en vez de con él."]),
         how=dict(
             en=[("Read the view first.", "Model, fields, anchors and permissions. Nothing is written before it knows where the change fits."),
                 ("Propose, do not write XML.", "The change goes into a draft record in the evolution ledger, not into loose XML."),
                 ("Show the diff.", "You see the one line that changes before anything is applied."),
                 ("Apply with a snapshot, undo on request.", "Odoo validates permissions and company, applies it and keeps a snapshot. The rollback is real.")],
             es=[("Leer la vista primero.", "Modelo, campos, anclajes y permisos. No se escribe nada antes de saber dónde encaja el cambio."),
                 ("Proponer, no escribir XML.", "El cambio entra en un registro en borrador del ledger de evolución, no en XML suelto."),
                 ("Enseñar el diff.", "Ves la línea que cambia antes de que se aplique nada."),
                 ("Aplicar con snapshot y deshacer.", "Odoo valida permisos y compañía, aplica y guarda un snapshot. La vuelta atrás es real.")]),
         change=dict(
             en=[("1", "line in the diff"), ("0", "core files touched"), ("1 click", "to undo")],
             es=[("1", "línea en el diff"), ("0", "ficheros del core tocados"), ("1 clic", "para deshacer")]),
         limits=dict(
             en=["This is OdooClaw Evolution. The rest of the series is OdooClaw as it ships today.",
                 "Production is still a versioned release decided by a person, and the agent never has more permissions than the user asking."],
             es=["Esto es OdooClaw Evolution. El resto de la serie es OdooClaw tal y como está hoy.",
                 "Producción sigue siendo un release versionado que decide una persona, y el agente nunca tiene más permisos que el usuario que pide."]),
         requires=dict(en="OdooClaw Evolution, with the change ledger enabled.",
                       es="OdooClaw Evolution, con el ledger de cambios activado.")),
]

INDEX = dict(
    title=dict(en="OdooClaw use cases: what it does in a real company",
               es="Casos de uso de OdooClaw: qué hace en una empresa real"),
    desc=dict(en="Seven everyday problems solved with OdooClaw: inbox, invoices, orders, cash, stock, WhatsApp and Odoo changes.",
              es="Siete problemas del día a día resueltos con OdooClaw: bandeja, facturas, pedidos, dinero, stock, WhatsApp y cambios en Odoo."),
    lead=dict(
        en="A fictional distributor, Faro Distribución, with 15 people, 500 products, 80 suppliers and 400 invoices a month. Each case is one of their mornings: the problem, how OdooClaw solves it, and what does not change.",
        es="Una distribuidora inventada, Faro Distribución, con 15 personas, 500 referencias, 80 proveedores y 400 facturas al mes. Cada caso es una de sus mañanas: el problema, cómo lo resuelve OdooClaw y qué no cambia."),
)


def _ul(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def _steps(items):
    return '<ol class="case-steps">' + "".join(
        f"<li><b>{t.rstrip('.')}.</b> {d}</li>" for t, d in items) + "</ol>"


def _metrics(items):
    return '<div class="case-metrics">' + "".join(
        f'<div class="case-metric"><span class="num">{v}</span><span>{l}</span></div>'
        for v, l in items) + "</div>"


def related(slug, locale, n=3):
    out = []
    items = [c for c in CASES if c["slug"] != slug]
    start = [c for c in CASES if c["slug"] == slug][0]["n"] % len(CASES)
    for i in range(n):
        c = CASES[(start + i) % len(CASES)]
        if c["slug"] == slug:
            continue
        href = f'/cases/{c["slug"]}/' if locale == "en" else f'/es/cases/{c["slug"]}/'
        out.append(
            f'<a class="card case-card" href="{href}">'
            f'<img src="/assets/img/cases/{c["slug"]}.jpg" alt="" width="400" height="500" loading="lazy">'
            f'<div class="card__body"><span class="case-card__cat">{c["cat"][locale]}</span>'
            f'<h3 class="card__title">{c["title"][locale]}</h3></div></a>')
    return "".join(out)


def case_body(c, locale):
    other = "/es" if locale == "en" else ""
    repo = REPO
    svc = "/services/" if locale == "en" else "/es/services/"
    idx = "/cases/" if locale == "en" else "/es/cases/"
    labels = dict(
        en=dict(kicker="Case study", problem="The problem", how="How it works",
                change="What changes", limits="What does not change",
                requires="Requires", more="More cases", repo="View the repository",
                services="Deployment and support", back="All cases", fictional="Faro Distribución is a fictional company used to explain the product.", video_lang=" The video is narrated in Spanish."),
        es=dict(kicker="Caso práctico", problem="El problema", how="Cómo funciona",
                change="Qué cambia", limits="Qué no cambia",
                requires="Requisitos", more="Más casos", repo="Ver el repositorio",
                services="Implantación y soporte", back="Todos los casos", fictional="Faro Distribución es una empresa inventada para explicar el producto.", video_lang=""),
    )[locale]
    schema = (
        '{"@context":"https://schema.org","@graph":['
        '{"@type":"Article","headline":%s,"description":%s,"inLanguage":"%s","author":{"@type":"Person","name":"Nicolás Ramos"}},'
        '{"@type":"VideoObject","name":%s,"description":%s,"thumbnailUrl":"https://odooclaw.dev/assets/img/cases/%s","contentUrl":"https://odooclaw.dev/assets/video/cases/%s","uploadDate":"2026-12-08","duration":"PT%s"}]}'
        % (_j(c["title"][locale]), _j(c["desc"][locale]), locale,
           _j(c["title"][locale]), _j(c["desc"][locale]), c["poster"], c["video"],
           c["duration"].replace(" s", "S"))
    )
    return schema, f'''
<section class="section" style="padding-top:40px">
  <div class="container container--narrow">
    <p class="eyebrow"><a href="{idx}">{labels["back"]}</a> · {c["cat"][locale]}</p>
    <h1>{c["title"][locale]}</h1>
    <p class="lead">{c["lead"][locale]}</p>
    <p class="small">{labels["kicker"]} {c["n"]} de {len(CASES)} · {c["duration"]}</p>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container container--narrow">
    <figure class="case-video">
      <video controls playsinline preload="none" poster="/assets/img/cases/{c["poster"]}" width="1080" height="1350" style="width:100%;max-width:420px;height:auto">
        <source src="/assets/video/cases/{c["video"]}" type="video/mp4">
        {"Your browser cannot play the video." if locale == "en" else "Tu navegador no puede reproducir el vídeo."}
      </video>
      <figcaption>{labels["fictional"]}{labels["video_lang"]}</figcaption>
    </figure>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container container--narrow case-body">
    <h2>{labels["problem"]}</h2>
    {''.join(f"<p>{p}</p>" for p in c["problem"][locale])}
    <h2>{labels["how"]}</h2>
    {_steps(c["how"][locale])}
    <h2>{labels["change"]}</h2>
    {_metrics(c["change"][locale])}
    <h2>{labels["limits"]}</h2>
    {_ul(c["limits"][locale])}
    <p class="small"><b>{labels["requires"]}:</b> {c["requires"][locale]}</p>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container container--narrow">
    <div class="case-cta">
      <a class="btn btn--primary" href="{repo}" rel="noopener">{labels["repo"]}</a>
      <a class="btn" href="{svc}">{labels["services"]}</a>
    </div>
    <h2>{labels["more"]}</h2>
    <div class="case-grid">{related(c["slug"], locale)}</div>
  </div>
</section>'''


def index_body(locale):
    en = locale == "en"
    idx = "/cases/" if en else "/es/cases/"
    cards = "".join(
        f'<a class="card case-card" href="{idx}{c["slug"]}/">'
        f'<img src="/assets/img/cases/{c["poster"]}" alt="" width="400" height="500" loading="lazy">'
        f'<div class="card__body"><span class="case-card__cat">{c["cat"][locale]}</span>'
        f'<h2 class="card__title">{c["title"][locale]}</h2>'
        f'<p class="small">{c["desc"][locale]}</p>'
        f'<span class="small">{c["duration"]}</span></div></a>'
        for c in CASES)
    cards += (f'<a class="card case-card case-card--cta" href="{REPO}" rel="noopener">'
              f'<div class="card__body"><span class="case-card__cat">{"Open source" if en else "Código abierto"}</span>'
              f'<h2 class="card__title">{"Run it on your own server" if en else "Pruébalo en tu servidor"}</h2>'
              f'<p class="small">{"MIT, no subscription, your data stays home." if en else "MIT, sin suscripción, tus datos se quedan en casa."}</p>'
              f'<span class="small">{"View the repository" if en else "Ver el repositorio"}</span></div></a>')
    more = ('Every case is a seven-part series on LinkedIn: one problem, one video, one post.'
            if en else
            'Cada caso es una pieza de una serie de siete en LinkedIn: un problema, un vídeo y un post.')
    return f'''
<section class="section" style="padding-top:40px">
  <div class="container container--narrow">
    <p class="eyebrow">{"Use cases" if en else "Casos de uso"}</p>
    <h1>{INDEX["title"][locale]}</h1>
    <p class="lead">{INDEX["lead"][locale]}</p>
    <p class="small">{more}</p>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container container--wide">
    <div class="case-grid case-grid--index">{cards}</div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container container--narrow">
    <div class="case-cta">
      <a class="btn btn--primary" href="{REPO}" rel="noopener">{"View the repository" if en else "Ver el repositorio"}</a>
      <a class="btn" href="{"/services/" if en else "/es/services/"}">{"Deployment and support" if en else "Implantación y soporte"}</a>
    </div>
  </div>
</section>'''


def _j(s):
    import json
    return json.dumps(s, ensure_ascii=False)


CSS = """
.eyebrow a { color: inherit; }
.case-video { margin: 0; }
.case-video video { display: block; width: 100%; max-width: 420px; height: auto; aspect-ratio: 4 / 5;
  object-fit: cover; margin: 0 auto; border-radius: var(--r-lg); background: #0B0710;
  box-shadow: 0 24px 60px rgba(11,7,16,.18); }
.case-video figcaption { margin-top: var(--s-3); text-align: center; font-size: .8125rem; color: var(--ink-500); }
.case-body h2 { margin-top: var(--s-7, 2.5rem); }
.case-body h2:first-child { margin-top: 0; }
.case-body p { margin: 0 0 var(--s-4); }
.case-body ul { margin: 0 0 var(--s-4); }
.case-steps { counter-reset: step; list-style: none; padding: 0; margin: var(--s-5) 0; }
.case-steps li { position: relative; padding: 0 0 var(--s-4) 44px; border-left: 1px solid var(--ink-100, #eee); margin-left: 14px; }
.case-steps li:last-child { border-left-color: transparent; padding-bottom: 0; }
.case-steps li::before { counter-increment: step; content: counter(step); position: absolute; left: -15px; top: -2px;
  width: 28px; height: 28px; border-radius: 50%; background: var(--violet-600, #9622AA); color: #fff;
  font-size: .8125rem; font-weight: 700; display: flex; align-items: center; justify-content: center; }
.case-metrics { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: var(--s-4); margin: var(--s-5) 0; }
.case-metric { border: 1px solid var(--ink-100, #eee); border-radius: var(--r-md); padding: var(--s-4); }
.case-metric .num { display: block; font-size: 1.75rem; font-weight: 800; letter-spacing: -.02em; color: var(--violet-700, #6D1A80); }
.case-metric span:last-child { font-size: .8125rem; color: var(--ink-500); }
.case-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: var(--s-5); margin-top: var(--s-5); }
.case-card { overflow: hidden; text-decoration: none; color: inherit; display: flex; flex-direction: column; }
.case-card img { width: 100%; height: auto; aspect-ratio: 4 / 5; object-fit: cover; display: block; }
.case-card__cat { font-size: .6875rem; letter-spacing: .08em; text-transform: uppercase; color: var(--violet-700, #6D1A80); font-weight: 700; }
.case-card .card__title { font-size: 1.0625rem; margin: var(--s-2) 0; }
.case-card--cta { background: #0B0710; color: #F4F1EA; justify-content: center; min-height: 320px; }
.case-card--cta .case-card__cat { color: #E9C7F2; }
.case-card--cta .small { color: rgba(244,241,234,.72); }
.case-cta { display: flex; flex-wrap: wrap; gap: var(--s-3); margin: var(--s-6) 0; }
@media (max-width: 640px) { .case-video video { max-width: 100%; } }
"""
