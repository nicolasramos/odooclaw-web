#!/usr/bin/env python3
"""Page bodies for the pages that have no mockup.

Copy comes from the approved copy deck (t_1c0edc6b) and the IA outlines.
Build variables use {{name}} and are resolved from build/data.json.
No em dashes. No banned words. Numbers only from the verified table.
"""

S = 'style="margin-top:var(--s-5)"'

# ---------------------------------------------------------------- quickstart
QS = {
"en": dict(
title="Quickstart: your first OdooClaw conversation",
desc="From a fresh install to a real answer in Odoo Discuss in six steps, including a write operation with confirmation.",
body=f'''
<section class="section" style="padding-top:40px">
  <div class="container container--narrow">
    <p class="breadcrumb"><a href="/docs/">Docs</a> <span>/</span> Quickstart</p>
    <h1 style="margin-top:var(--s-4)">Your first conversation</h1>
    <p class="lead" {S}>You have installed the runtime and the module. Six steps to a real answer, including one that writes.</p>
    <div class="steps" {S}>
      <div class="step"><div class="step__num">1</div><div class="step__body">
        <h3 class="step__title">Find the bot in Discuss</h3>
        <p>Log in as a normal user and open Discuss. The OdooClaw bot appears in the direct messages list. If it is not there, the module is installed but the bot user is archived: unarchive it in Settings, Users.</p>
      </div></div>
      <div class="step"><div class="step__num">2</div><div class="step__body">
        <h3 class="step__title">Ask a read-only question</h3>
        <p>Open a direct message and ask: <em>how many draft vendor bills do I have?</em> The answer comes from your database, with the permissions of your own user.</p>
      </div></div>
      <div class="step"><div class="step__num">3</div><div class="step__body">
        <h3 class="step__title">Watch the tool call</h3>
        <p>While it works, the chat shows the tool call and its duration. That line is the whole product in one view: a named tool, a real query, a real answer.</p>
      </div></div>
      <div class="step"><div class="step__num">4</div><div class="step__body">
        <h3 class="step__title">Ask for a write, and confirm</h3>
        <p>Drop a supplier invoice PDF into the chat and ask it to create the vendor bill. OdooClaw reads the PDF, shows what it understood, and creates the bill as a draft. Destructive operations stop until someone confirms; drafts do not.</p>
      </div></div>
      <div class="step"><div class="step__num">5</div><div class="step__body">
        <h3 class="step__title">Check the result in Odoo</h3>
        <p>Open the vendor bill it created. It is a normal draft bill: same form, same workflow, same accounting. The assistant adds nothing Odoo cannot do by hand.</p>
      </div></div>
      <div class="step"><div class="step__num">6</div><div class="step__body">
        <h3 class="step__title">Where the logs are</h3>
        <p>The gateway logs every turn: the tools chosen, the calls made, the time each took. When an answer looks wrong, the log tells you whether the model, the tool or the data is the one to talk to.</p>
      </div></div>
    </div>
    <h2 {S}>What to try next</h2>
    <ul>
      <li><a class="link-arrow" href="/docs/ocr/">The invoice OCR path, end to end</a></li>
      <li><a class="link-arrow" href="/docs/tools/">The tool catalogue by domain</a></li>
      <li><a class="link-arrow" href="/docs/architecture/">How the pieces connect</a></li>
    </ul>
  </div>
</section>'''),
"es": dict(
title="Primeros pasos: tu primera conversación con OdooClaw",
desc="De una instalación nueva a una respuesta real en el chat de Odoo en seis pasos, incluida una escritura con confirmación.",
body=f'''
<section class="section" style="padding-top:40px">
  <div class="container container--narrow">
    <p class="breadcrumb"><a href="/es/docs/">Docs</a> <span>/</span> Primeros pasos</p>
    <h1 style="margin-top:var(--s-4)">Tu primera conversación</h1>
    <p class="lead" {S}>Ya tienes el entorno y el módulo instalados. Seis pasos hasta una respuesta real, incluida una que escribe.</p>
    <div class="steps" {S}>
      <div class="step"><div class="step__num">1</div><div class="step__body">
        <h3 class="step__title">Busca el bot en el chat</h3>
        <p>Entra como un usuario normal y abre el chat de Odoo. El bot de OdooClaw aparece en los mensajes directos. Si no está, el módulo está instalado pero el usuario del bot está archivado: desarchívalo en Ajustes, Usuarios.</p>
      </div></div>
      <div class="step"><div class="step__num">2</div><div class="step__body">
        <h3 class="step__title">Haz una pregunta de solo lectura</h3>
        <p>Abre un mensaje directo y pregunta: <em>¿cuántas facturas de proveedor en borrador tengo?</em> La respuesta sale de tu base de datos, con los permisos de tu propio usuario.</p>
      </div></div>
      <div class="step"><div class="step__num">3</div><div class="step__body">
        <h3 class="step__title">Mira la llamada a la herramienta</h3>
        <p>Mientras trabaja, el chat muestra la llamada a la herramienta y su duración. Esa línea es el producto entero en una vista: una herramienta con nombre, una consulta real, una respuesta real.</p>
      </div></div>
      <div class="step"><div class="step__num">4</div><div class="step__body">
        <h3 class="step__title">Pide una escritura y confirma</h3>
        <p>Suelta un PDF de una factura de proveedor en el chat y pide que cree la factura. OdooClaw lee el PDF, muestra lo que ha entendido y crea la factura en borrador. Las operaciones destructivas se detienen hasta que alguien confirma; los borradores no.</p>
      </div></div>
      <div class="step"><div class="step__num">5</div><div class="step__body">
        <h3 class="step__title">Comprueba el resultado en Odoo</h3>
        <p>Abre la factura de proveedor creada. Es una factura en borrador normal: el mismo formulario, el mismo flujo, la misma contabilidad. El asistente no añade nada que Odoo no pueda hacer a mano.</p>
      </div></div>
      <div class="step"><div class="step__num">6</div><div class="step__body">
        <h3 class="step__title">Dónde están los registros</h3>
        <p>La pasarela registra cada turno: las herramientas elegidas, las llamadas hechas y el tiempo de cada una. Cuando una respuesta parece mala, el registro te dice si el problema está en el modelo, en la herramienta o en los datos.</p>
      </div></div>
    </div>
    <h2 {S}>Qué probar después</h2>
    <ul>
      <li><a class="link-arrow" href="/es/docs/ocr/">El OCR de facturas de principio a fin</a></li>
      <li><a class="link-arrow" href="/docs/tools/">El catálogo de herramientas por dominio</a></li>
      <li><a class="link-arrow" href="/es/docs/architecture/">Cómo encajan las piezas</a></li>
    </ul>
  </div>
</section>'''),
}

# -------------------------------------------------------------- architecture
ARCH_SVG = '''<svg viewBox="0 0 880 300" role="img" aria-label="Diagram: Odoo Discuss sends a webhook to the gateway, the gateway calls the model and the MCP tools, and the answer is posted back in the chat" style="width:100%;height:auto;font-family:var(--font-mono);font-size:12px">
  <defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 10 5 0 10z" fill="var(--ink-400)"/></marker></defs>
  <g fill="none" stroke="var(--ink-300)" stroke-width="1.2">
    <rect x="16" y="100" width="180" height="100" rx="10" fill="var(--paper)"/>
    <rect x="350" y="60" width="180" height="180" rx="10" fill="var(--violet-50)" stroke="var(--violet-300)"/>
    <rect x="684" y="20" width="180" height="96" rx="10" fill="var(--paper)"/>
    <rect x="684" y="184" width="180" height="96" rx="10" fill="var(--paper)"/>
  </g>
  <g fill="var(--ink-900)">
    <text x="106" y="140" text-anchor="middle" font-weight="600">Odoo</text>
    <text x="106" y="160" text-anchor="middle" fill="var(--ink-500)">Discuss + module</text>
    <text x="440" y="140" text-anchor="middle" font-weight="600" fill="var(--violet-700)">Gateway</text>
    <text x="440" y="160" text-anchor="middle" fill="var(--ink-500)">tool selection</text>
    <text x="440" y="176" text-anchor="middle" fill="var(--ink-500)">ToolGuard</text>
    <text x="774" y="62" text-anchor="middle" font-weight="600">Your model</text>
    <text x="774" y="82" text-anchor="middle" fill="var(--ink-500)">local or OpenAI API</text>
    <text x="774" y="226" text-anchor="middle" font-weight="600">6 MCP servers</text>
    <text x="774" y="246" text-anchor="middle" fill="var(--ink-500)">odoo-manager, ocr, stt, tts…</text>
  </g>
  <g stroke="var(--ink-400)" stroke-width="1.4" fill="none" marker-end="url(#ar)">
    <path d="M196 150 H344"/>
    <path d="M536 120 H678"/>
    <path d="M536 180 H678"/>
    <path d="M684 260 C 480 320, 220 260, 106 210 V206" stroke-dasharray="4 4"/>
  </g>
  <g fill="var(--ink-500)" font-size="11">
    <text x="270" y="140" text-anchor="middle">webhook</text>
    <text x="607" y="112" text-anchor="middle">chat</text>
    <text x="607" y="172" text-anchor="middle">tools</text>
    <text x="390" y="290" text-anchor="middle">the reply is posted back in the same chat, as the bot</text>
  </g>
</svg>'''

def arch_body(loc):
    en = loc == "en"
    t = (dict if en else dict)(
      h1="How OdooClaw works" if en else "Cómo funciona OdooClaw",
      lead=("How the pieces connect, who the assistant acts as, and where your data stays." if en
            else "Cómo encajan las piezas, a quién representa el asistente y dónde quedan tus datos."),
    )
    if en:
      main = f'''
    <h2 id="two-pieces">The two pieces</h2>
    <p><b>The gateway</b> is a small server you run: it holds the model connection, chooses the tools each turn needs, validates every call through ToolGuard, and keeps the conversation state. <b>The Odoo module</b> (<code>mail_bot_odooclaw</code>) is deliberately thin: it catches messages that mention the bot, posts them to the gateway, and publishes the answer back in the same chat.</p>
    <h2 id="path">The message path</h2>
    <div {S}>{ARCH_SVG}</div>
    <ol>
      <li>A message in Discuss mentions the bot. Odoo posts a webhook to the gateway in the background.</li>
      <li>The gateway picks the tools this turn needs, not all of them.</li>
      <li>Your model calls those tools with the identity of the user who asked.</li>
      <li>Odoo posts the answer in the same chat, as the bot.</li>
    </ol>
    <h2 id="servers">The six MCP servers enabled by default</h2>
    <table class="table">
      <thead><tr><th>Server</th><th>What it exposes</th></tr></thead>
      <tbody>
        <tr><td><code>odoo-manager</code></td><td>The 134 Odoo tools: records, accounting, stock, sales, projects, views.</td></tr>
        <tr><td><code>ocr-invoice</code></td><td>Invoice reading and the document review path.</td></tr>
        <tr><td><code>whisper-stt</code></td><td>Voice notes in: speech to text.</td></tr>
        <tr><td><code>edge-tts</code></td><td>Voice notes out: text to speech.</td></tr>
        <tr><td><code>rlm-utils</code></td><td>Utilities for long-context work.</td></tr>
        <tr><td><code>rlm-kernel</code></td><td>A persistent Python kernel for data-heavy turns.</td></tr>
      </tbody>
    </table>
    <h2 id="model">Where the model sits</h2>
    <p>By default the gateway runs the two small OdooClaw models locally: Light 1.2B for chat and tool calls, Vision for documents. The gateway also speaks the OpenAI-compatible API, so you can point it at any model you already run, or at a cloud endpoint if you choose to. If you choose a cloud provider, your prompts go to that provider; with a local model nothing leaves the server.</p>
    <h2 id="databases">Multi-database routing</h2>
    <p>One gateway can serve several Odoo databases. Each request carries its database and user, and the tool calls run in that context. Nothing from one database is visible from another conversation.</p>
    <h2 id="state">What is stateless and what persists</h2>
    <p>The turn is stateless: each message is answered from the conversation and the data, not from hidden server state. What persists is explicit: the workspace on disk, the memory and knowledge base (see <a href="/docs/memory/">memory</a>), and the logs.</p>
    <h2 id="limits">Limits, stated plainly</h2>
    <ul>
      <li>One turn at a time per conversation; long turns have a timeout.</li>
      <li>Tool selection is per turn: the model sees the tools it asked for, not an unbounded list.</li>
      <li>Throughput depends on your hardware. See <a href="/benchmarks/">the measured ladder</a>.</li>
    </ul>'''
    else:
      main = f'''
    <h2 id="two-pieces">Las dos piezas</h2>
    <p><b>La pasarela</b> es un servidor pequeño que corres tú: guarda la conexión con el modelo, elige las herramientas que necesita cada turno, valida cada llamada con ToolGuard y mantiene el estado de la conversación. <b>El módulo de Odoo</b> (<code>mail_bot_odooclaw</code>) es a propósito muy fino: coge los mensajes que mencionan al bot, los manda a la pasarela y publica la respuesta en el mismo chat.</p>
    <h2 id="path">El recorrido del mensaje</h2>
    <div {S}>{ARCH_SVG}</div>
    <ol>
      <li>Un mensaje en el chat menciona al bot. Odoo lanza un webhook a la pasarela en segundo plano.</li>
      <li>La pasarela elige las herramientas que necesita este turno, no todas.</li>
      <li>Tu modelo llama a esas herramientas con la identidad del usuario que preguntó.</li>
      <li>Odoo publica la respuesta en el mismo chat, como el bot.</li>
    </ol>
    <h2 id="servers">Los seis servidores MCP activados por defecto</h2>
    <table class="table">
      <thead><tr><th>Servidor</th><th>Qué expone</th></tr></thead>
      <tbody>
        <tr><td><code>odoo-manager</code></td><td>Las 134 herramientas de Odoo: registros, contabilidad, stock, ventas, proyectos, vistas.</td></tr>
        <tr><td><code>ocr-invoice</code></td><td>Lectura de facturas y el flujo de revisión de documentos.</td></tr>
        <tr><td><code>whisper-stt</code></td><td>Notas de voz de entrada: de audio a texto.</td></tr>
        <tr><td><code>edge-tts</code></td><td>Notas de voz de salida: de texto a audio.</td></tr>
        <tr><td><code>rlm-utils</code></td><td>Utilidades para trabajo con contexto largo.</td></tr>
        <tr><td><code>rlm-kernel</code></td><td>Un kernel de Python persistente para turnos con muchos datos.</td></tr>
      </tbody>
    </table>
    <h2 id="model">Dónde está el modelo</h2>
    <p>Por defecto la pasarela usa los dos modelos pequeños de OdooClaw en local: Light 1.2B para chat y llamadas a herramientas, y Vision para documentos. La pasarela también habla la API compatible con OpenAI, así que puedes apuntarla al modelo que ya tengas, o a un endpoint de nube si lo eliges. Si eliges un proveedor de nube, tus mensajes van a ese proveedor; con un modelo local no sale nada del servidor.</p>
    <h2 id="databases">Varias bases de datos</h2>
    <p>Una pasarela puede atender varias bases de datos de Odoo. Cada petición lleva su base y su usuario, y las llamadas a herramientas se ejecutan en ese contexto. Nada de una base de datos es visible desde la conversación de otra.</p>
    <h2 id="state">Qué no guarda y qué persiste</h2>
    <p>El turno no guarda estado: cada mensaje se responde desde la conversación y los datos, no desde un estado oculto del servidor. Lo que persiste es explícito: el espacio de trabajo en disco, la memoria y la base de conocimiento (ver <a href="/docs/memory/">memoria</a>) y los registros.</p>
    <h2 id="limits">Los límites, dichos claros</h2>
    <ul>
      <li>Un turno cada vez por conversación; los turnos largos tienen tiempo máximo.</li>
      <li>La selección de herramientas es por turno: el modelo ve las herramientas que pidió, no una lista infinita.</li>
      <li>El rendimiento depende de tu hardware. Mira <a href="/benchmarks/">la tabla medida</a>.</li>
    </ul>'''
    return main

ARCH = {
 "en": dict(title="OdooClaw architecture: gateway, model, MCP tools",
            desc="How OdooClaw connects Odoo Discuss to a local model through six MCP servers, with a diagram and the message path step by step.",
            h1="How OdooClaw works",
            lead="How the pieces connect, who the assistant acts as, and where your data stays.",
            main=arch_body("en")),
 "es": dict(title="Arquitectura de OdooClaw: pasarela, modelo y herramientas MCP",
            desc="Cómo conecta OdooClaw el chat de Odoo con un modelo local a través de seis servidores MCP, con diagrama y el recorrido del mensaje.",
            h1="Cómo funciona OdooClaw",
            lead="Cómo encajan las piezas, a quién representa el asistente y dónde quedan tus datos.",
            main=arch_body("es")),
}

# ------------------------------------------------------------------ security
def sec_body(en):
    if en:
      return '''
    <h2 id="plain">In plain language</h2>
    <ul>
      <li>Your data stays on your server when you run a local model.</li>
      <li>The assistant acts as the person who asked, never as a superuser.</li>
      <li>Destructive calls stop until someone confirms.</li>
      <li>Proactive messages fail closed: a user the system cannot classify never receives one.</li>
      <li>The runtime sends no usage data to the maintainer. If you choose a cloud model provider, your prompts go to that provider instead.</li>
    </ul>
    <h2 id="permissions">Permission inheritance</h2>
    <p>Odoo already has the model you need: access rights per model and per group, plus record rules that scope rows per user. The assistant runs its tool calls as the asking user, so those rules apply exactly as they do when that person opens the form. There is no second permission system to audit, and nothing the assistant can see that the user cannot.</p>
    <h2 id="toolguard">ToolGuard</h2>
    <p>Every tool call passes ToolGuard before it reaches Odoo:</p>
    <ul>
      <li><b>Schema validation.</b> Arguments are checked against the tool schema; a malformed call never reaches a record.</li>
      <li><b>Model allowlist.</b> Tools may only touch models the deployment allows, from the Odoo model registry.</li>
      <li><b>Destructive gating.</b> Calls that delete or irreversibly change records require an explicit confirmation in the chat.</li>
    </ul>
    <h2 id="destructive">What counts as destructive</h2>
    <p>Deletions and irreversible state changes require confirmation. Creating a draft does not: a draft can be unchecked, corrected or discarded inside Odoo, and that is the shape most writes take.</p>
    <h2 id="routing">Reply routing and privacy</h2>
    <p>Answers go back to the channel the question came from. A direct message stays a direct message; the assistant never posts a user's data into a channel that user did not write from. A user the system cannot classify receives no proactive message at all.</p>
    <h2 id="transport">Transport</h2>
    <p>Between Odoo and the gateway: a shared reply token and, in production, TLS in front of both ends. Place the gateway on the same network as your Odoo; it needs no inbound port from the internet.</p>
    <h2 id="logging">What is logged</h2>
    <p>The gateway logs turns, tool calls and durations for debugging. Logs live on your server, under your retention policy. Nothing is shipped anywhere.</p>
    <h2 id="report">Reporting a vulnerability</h2>
    <p>Security issues go to the address on the <a href="/docs/security/disclosure/">disclosure page</a>, never to a public issue. Machine readable: <a href="/.well-known/security.txt">security.txt</a>.</p>'''
    else:
      return '''
    <h2 id="plain">En lenguaje claro</h2>
    <ul>
      <li>Tus datos se quedan en tu servidor si usas un modelo local.</li>
      <li>El asistente actúa como la persona que pregunta, nunca como superusuario.</li>
      <li>Las llamadas destructivas se detienen hasta que alguien confirma.</li>
      <li>Los mensajes proactivos fallan en cerrado: un usuario que el sistema no clasifica nunca recibe uno.</li>
      <li>El entorno no manda datos de uso al mantenedor. Si eliges un proveedor de nube para el modelo, tus mensajes sí van a ese proveedor.</li>
    </ul>
    <h2 id="permissions">Herencia de permisos</h2>
    <p>Odoo ya tiene el modelo que hace falta: derechos de acceso por modelo y por grupo, más reglas de registro que acotan las filas por usuario. El asistente ejecuta sus llamadas como el usuario que pregunta, así que esas reglas se aplican igual que cuando esa persona abre el formulario. No hay un segundo sistema de permisos que auditar, y el asistente no ve nada que esa persona no pueda ver.</p>
    <h2 id="toolguard">ToolGuard</h2>
    <p>Cada llamada a herramienta pasa por ToolGuard antes de llegar a Odoo:</p>
    <ul>
      <li><b>Validación de esquema.</b> Los argumentos se comprueban contra el esquema de la herramienta; una llamada malformada nunca llega a un registro.</li>
      <li><b>Lista de modelos permitidos.</b> Las herramientas solo pueden tocar los modelos que el despliegue permita, desde el registro de modelos de Odoo.</li>
      <li><b>Freno a lo destructivo.</b> Las llamadas que borran o cambian registros de forma irreversible piden una confirmación explícita en el chat.</li>
    </ul>
    <h2 id="destructive">Qué cuenta como destructivo</h2>
    <p>Borrados y cambios de estado irreversibles requieren confirmación. Crear un borrador no: un borrador se puede desmarcar, corregir o descartar dentro de Odoo, y esa es la forma de la mayoría de las escrituras.</p>
    <h2 id="routing">Respuestas y privacidad</h2>
    <p>Las respuestas vuelven al canal del que vino la pregunta. Un mensaje directo se queda en mensaje directo; el asistente nunca publica los datos de un usuario en un canal desde el que ese usuario no escribió. Un usuario que el sistema no puede clasificar no recibe ningún mensaje proactivo.</p>
    <h2 id="transport">Transporte</h2>
    <p>Entre Odoo y la pasarela: un token de respuesta compartido y, en producción, TLS delante de los dos extremos. Pon la pasarela en la misma red que tu Odoo; no necesita ningún puerto abierto desde internet.</p>
    <h2 id="logging">Qué se registra</h2>
    <p>La pasarela registra turnos, llamadas a herramientas y duraciones para depurar. Los registros viven en tu servidor, bajo tu política de retención. No se envía nada a ningún sitio.</p>
    <h2 id="report">Avisar de una vulnerabilidad</h2>
    <p>Los fallos de seguridad van a la dirección de la <a href="/docs/security/disclosure/">página de divulgación</a>, nunca a un issue público. Legible por máquinas: <a href="/.well-known/security.txt">security.txt</a>.</p>'''

SEC = {
 "en": dict(title="OdooClaw security model and permissions",
            desc="How OdooClaw inherits Odoo permissions, gates destructive operations with ToolGuard and keeps every record on your server.",
            h1="Security and permissions",
            lead="The page for the cautious buyer. Everything here is how the software behaves, not a promise.",
            main=sec_body(True)),
 "es": dict(title="Seguridad y permisos en OdooClaw",
            desc="Cómo hereda OdooClaw los permisos de Odoo, frena las operaciones destructivas con ToolGuard y mantiene los registros en tu servidor.",
            h1="Seguridad y permisos",
            lead="La página para el comprador prudente. Todo lo de aquí es cómo se comporta el software, no una promesa.",
            main=sec_body(False)),
}

# -------------------------------------------------------------- configuration
CFG = dict(
title="Configuring OdooClaw: models, ports and limits",
desc="The decisions behind the OdooClaw config file: which model answers, which ports it listens on, which models tools may touch.",
h1="Configuration",
lead="Every option lives, documented, in <code>config.example.json</code> in the repository. This page covers the decisions, not every key.",
main='''
    <h2 id="model">Which model answers</h2>
    <p>The default is the pair of small OdooClaw models (Light 1.2B for chat, Vision for documents), downloaded by the installer from Hugging Face. To use a model you already run, point the chat endpoint at any OpenAI-compatible server (llama.cpp, vLLM, Ollama, oMLX) and keep the vision endpoint on the Vision model or disable document reading. The exact keys and the swap procedure are on <a href="/docs/models/">the models page</a>; the tradeoff is on <a href="/benchmarks/">the benchmarks page</a>: smaller models answer faster with fewer tools in play.</p>
    <h2 id="ports">Ports and network placement</h2>
    <p>The installer prints the two ports it wrote: one for the chat model endpoint and one for vision. The gateway talks to Odoo over HTTP with a shared reply token. Keep both on the private network; nothing on the gateway needs to face the public internet.</p>
    <h2 id="allowlist">What tools may touch</h2>
    <p>The model allowlist decides which Odoo models the tools can read or write. Start from the defaults, which cover accounting, sales, stock, projects and HR, and widen deliberately. The <a href="/docs/security/">security page</a> explains how ToolGuard enforces it.</p>
    <h2 id="features">Feature flags</h2>
    <ul>
      <li><a href="/docs/proactive/">Proactive assistance</a>: off by default.</li>
      <li><a href="/docs/memory/">Memory and knowledge base</a>: per workspace, on disk.</li>
      <li><a href="/docs/voice/">Voice</a>: speech in and out, via the two audio MCP servers.</li>
    </ul>
    <h2 id="limits">Limits worth knowing</h2>
    <p>Turn timeouts, one active turn per conversation, and pagination defaults on list tools. If a deployment needs different numbers, they are configuration, not code.</p>
    <div class="callout callout--neutral"><svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><circle cx="8" cy="8" r="6.5" stroke="currentColor" stroke-width="1.3"/><path d="M8 7v4M8 5h.01" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg><div>The installer writes the config and prints what it wrote. Re-running it after an upgrade keeps your edits: see <a href="/docs/upgrade/">upgrading</a>.</div></div>''',
)

# ---------------------------------------------------------------- channels
CHN = {
 "en": dict(title="Channels: Telegram, Discord, Slack and WhatsApp",
            desc="Enable Telegram, Discord, Slack, WhatsApp or WeCom next to Odoo: credentials, who may talk to the bot, and when it answers in groups.",
            h1="Channels",
            lead="Odoo works out of the box. Every other channel is optional, off by default, and configured in the same file.",
            main='''
    <p>Channels live under <code>channels</code> in <code>config.json</code>. Each one has <code>enabled</code>, an <code>allow_from</code> allowlist and, for group chats, a <code>group_trigger</code>. Enabling one never affects another: a Telegram chat and an Odoo thread keep separate conversation state.</p>
    <h2 id="allow">The setting that matters: <code>allow_from</code></h2>
    <p><code>allow_from</code> lists the sender IDs allowed to use the bot. <b>An empty list means everyone.</b> That is right for a private Odoo gateway and wrong for a public Telegram bot: list your user ID, not your username. In groups, anyone who can post can trigger the bot unless <code>group_trigger</code> narrows it.</p>
    <div class="callout callout--neutral"><svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M8 1.5 15 14H1L8 1.5Z" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round"/><path d="M8 6v3.5M8 11.5h.01" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg><div>Tools run with the Odoo permissions of the person asking, so record rules still apply. The allowlist protects your model budget and your chat surface.</div></div>
    <h2 id="group">Group chats</h2>
    <p>With no <code>group_trigger</code> the bot answers every message in a group it belongs to. Two ways to narrow it: <code>{"mention_only": true}</code> answers only when mentioned, and <code>{"prefixes": ["!claw"]}</code> answers only to messages starting with a prefix. A mention always wins.</p>
    <h2 id="telegram">Telegram in four steps</h2>
    <ol>
      <li>Talk to <b>@BotFather</b>, send <code>/newbot</code>, copy the token.</li>
      <li>Send any message to <b>@userinfobot</b> and copy your numeric ID.</li>
      <li>Enable the channel with that token and that ID.</li>
      <li>Restart the gateway and message the bot.</li>
    </ol>
    <div class="code"><div class="code__head"><span class="code__lang">json</span><button class="copy-btn" type="button">Copy</button></div><pre>"telegram": {
  "enabled": true,
  "token": "123456789:AA...",
  "allow_from": ["123456789"],
  "group_trigger": { "mention_only": true }
}</pre></div>
    <h2 id="others">Discord</h2>
    <p>Create an application in the Discord developer portal, add a bot, copy the token, enable <b>Message Content Intent</b> and invite it with the <code>bot</code> scope.</p>
    <div class="code"><div class="code__head"><span class="code__lang">json</span><button class="copy-btn" type="button">Copy</button></div><pre>"discord": {
  "enabled": true,
  "token": "YOUR_DISCORD_BOT_TOKEN",
  "group_trigger": { "mention_only": true }
}</pre></div>
    <h2 id="slack">Slack</h2>
    <p>Socket Mode, so no public URL. Create the app, enable Socket Mode, generate the app token, install the app and copy the bot token.</p>
    <div class="code"><div class="code__head"><span class="code__lang">json</span><button class="copy-btn" type="button">Copy</button></div><pre>"slack": {
  "enabled": true,
  "bot_token": "xoxb-...",
  "app_token": "xapp-..."
}</pre></div>
    <h2 id="whatsapp">WhatsApp</h2>
    <p>Two backends: a bridge you run, or native mode with a QR scan.</p>
    <div class="code"><div class="code__head"><span class="code__lang">json</span><button class="copy-btn" type="button">Copy</button></div><pre>"whatsapp": {
  "enabled": true,
  "use_native": false,
  "bridge_url": "ws://localhost:3001"
}
// native mode:
"whatsapp": {
  "enabled": true,
  "use_native": true,
  "session_store_path": "~/.odooclaw/whatsapp.db"
}</pre></div>
    <p>Native mode needs a binary built with <code>make build-whatsapp-native</code>; the default build logs that native WhatsApp is not compiled in. The session lives in SQLite and survives restarts.</p>
    <h2 id="wecom">WeCom, Feishu, DingTalk</h2>
    <div class="code"><div class="code__head"><span class="code__lang">json</span><button class="copy-btn" type="button">Copy</button></div><pre>"wecom":       { "enabled": true, "token": "...", "encoding_aes_key": "...", "webhook_url": "..." },
"wecom_app":   { "enabled": true, "corp_id": "...", "corp_secret": "...", "agent_id": 1000002, "token": "...", "encoding_aes_key": "..." },
"wecom_aibot": { "enabled": true, "token": "...", "encoding_aes_key": "...", "max_steps": 5 },
"feishu":      { "enabled": true, "app_id": "cli_...", "app_secret": "...", "encrypt_key": "...", "verification_token": "..." },
"dingtalk":    { "enabled": true, "client_id": "...", "client_secret": "..." }</pre></div>
    <h2 id="more">LINE, QQ, OneBot, MaixCam</h2>
    <div class="code"><div class="code__head"><span class="code__lang">json</span><button class="copy-btn" type="button">Copy</button></div><pre>"line":    { "enabled": true, "channel_secret": "...", "channel_access_token": "...", "webhook_path": "/webhook/line" },
"qq":      { "enabled": true, "app_id": "...", "app_secret": "..." },
"onebot":  { "enabled": true, "ws_url": "ws://127.0.0.1:6700", "reconnect_interval": 5 },
"maixcam": { "enabled": true, "host": "192.168.1.50", "port": 8080 }</pre></div>
    <p>LINE needs a public HTTPS endpoint pointing at <code>webhook_path</code>. The other three are for self-hosted gateways and hardware demos; <code>maixcam</code> has no authentication beyond <code>allow_from</code>.</p>
    <h2 id="models">A different model per channel</h2>
    <p>Bindings route traffic to an agent, and each agent can carry its own model and workspace. The routing rules are on <a href="/docs/architecture/">the architecture page</a>; the full reference, with every key and the troubleshooting table, is <a href="https://github.com/nicolasramos/odooclaw/blob/main/odooclaw/docs/CHANNELS.md" rel="noopener">docs/CHANNELS.md</a> in the repository.</p>'''),
 "es": dict(title="Canales: Telegram, Discord, Slack y WhatsApp",
            desc="Activa Telegram, Discord, Slack, WhatsApp o WeCom junto a Odoo: credenciales, quién puede hablar con el bot y cuándo responde en grupos.",
            h1="Canales",
            lead="Odoo funciona sin configurar nada. El resto de canales son opcionales, vienen apagados y se configuran en el mismo fichero.",
            main='''
    <p>Los canales viven bajo <code>channels</code> en <code>config.json</code>. Cada uno tiene <code>enabled</code>, una lista <code>allow_from</code> y, para grupos, un <code>group_trigger</code>. Activar uno no afecta a otro: un chat de Telegram y un hilo de Odoo mantienen estados separados.</p>
    <h2 id="allow">El ajuste que importa: <code>allow_from</code></h2>
    <p><code>allow_from</code> es la lista de identificadores autorizados. <b>Una lista vacía significa todos.</b> Eso está bien en una pasarela privada de Odoo y mal en un bot público de Telegram: pon tu ID numérico, no tu nombre de usuario. En grupos, cualquiera que pueda escribir puede activar el bot salvo que <code>group_trigger</code> lo limite.</p>
    <div class="callout callout--neutral"><svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M8 1.5 15 14H1L8 1.5Z" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round"/><path d="M8 6v3.5M8 11.5h.01" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg><div>Las herramientas se ejecutan con los permisos de Odoo de quien pregunta, así que las reglas de registro siguen aplicándose. La lista protege tu gasto de modelo y la superficie de chat.</div></div>
    <h2 id="group">Chats de grupo</h2>
    <p>Sin <code>group_trigger</code> el bot responde a todos los mensajes del grupo. Dos formas de limitarlo: <code>{"mention_only": true}</code> responde solo cuando lo mencionan, y <code>{"prefixes": ["!claw"]}</code> solo a mensajes que empiezan por un prefijo. Una mención siempre gana.</p>
    <h2 id="telegram">Telegram en cuatro pasos</h2>
    <ol>
      <li>Habla con <b>@BotFather</b>, envía <code>/newbot</code> y copia el token.</li>
      <li>Envía cualquier mensaje a <b>@userinfobot</b> y copia tu ID numérico.</li>
      <li>Activa el canal con ese token y ese ID.</li>
      <li>Reinicia la pasarela y escribe al bot.</li>
    </ol>
    <div class="code"><div class="code__head"><span class="code__lang">json</span><button class="copy-btn" type="button">Copy</button></div><pre>"telegram": {
  "enabled": true,
  "token": "123456789:AA...",
  "allow_from": ["123456789"],
  "group_trigger": { "mention_only": true }
}</pre></div>
    <h2 id="others">Discord</h2>
    <p>Crea una aplicación en el portal de desarrolladores de Discord, añade un bot, copia el token, activa <b>Message Content Intent</b> e invítalo con el scope <code>bot</code>.</p>
    <div class="code"><div class="code__head"><span class="code__lang">json</span><button class="copy-btn" type="button">Copy</button></div><pre>"discord": {
  "enabled": true,
  "token": "YOUR_DISCORD_BOT_TOKEN",
  "group_trigger": { "mention_only": true }
}</pre></div>
    <h2 id="slack">Slack</h2>
    <p>Socket Mode, así que no necesita URL pública. Crea la app, activa Socket Mode, genera el token de app, instala la app y copia el token de bot.</p>
    <div class="code"><div class="code__head"><span class="code__lang">json</span><button class="copy-btn" type="button">Copy</button></div><pre>"slack": {
  "enabled": true,
  "bot_token": "xoxb-...",
  "app_token": "xapp-..."
}</pre></div>
    <h2 id="whatsapp">WhatsApp</h2>
    <p>Dos backends: un puente que ejecutas tú, o modo nativo con escaneo de QR.</p>
    <div class="code"><div class="code__head"><span class="code__lang">json</span><button class="copy-btn" type="button">Copy</button></div><pre>"whatsapp": {
  "enabled": true,
  "use_native": false,
  "bridge_url": "ws://localhost:3001"
}
// modo nativo:
"whatsapp": {
  "enabled": true,
  "use_native": true,
  "session_store_path": "~/.odooclaw/whatsapp.db"
}</pre></div>
    <p>El modo nativo necesita un binario compilado con <code>make build-whatsapp-native</code>; el build por defecto avisa de que WhatsApp nativo no está incluido. La sesión vive en SQLite y sobrevive a los reinicios.</p>
    <h2 id="wecom">WeCom, Feishu, DingTalk</h2>
    <div class="code"><div class="code__head"><span class="code__lang">json</span><button class="copy-btn" type="button">Copy</button></div><pre>"wecom":       { "enabled": true, "token": "...", "encoding_aes_key": "...", "webhook_url": "..." },
"wecom_app":   { "enabled": true, "corp_id": "...", "corp_secret": "...", "agent_id": 1000002, "token": "...", "encoding_aes_key": "..." },
"wecom_aibot": { "enabled": true, "token": "...", "encoding_aes_key": "...", "max_steps": 5 },
"feishu":      { "enabled": true, "app_id": "cli_...", "app_secret": "...", "encrypt_key": "...", "verification_token": "..." },
"dingtalk":    { "enabled": true, "client_id": "...", "client_secret": "..." }</pre></div>
    <h2 id="more">LINE, QQ, OneBot, MaixCam</h2>
    <div class="code"><div class="code__head"><span class="code__lang">json</span><button class="copy-btn" type="button">Copy</button></div><pre>"line":    { "enabled": true, "channel_secret": "...", "channel_access_token": "...", "webhook_path": "/webhook/line" },
"qq":      { "enabled": true, "app_id": "...", "app_secret": "..." },
"onebot":  { "enabled": true, "ws_url": "ws://127.0.0.1:6700", "reconnect_interval": 5 },
"maixcam": { "enabled": true, "host": "192.168.1.50", "port": 8080 }</pre></div>
    <p>LINE exige un endpoint HTTPS público que apunte a <code>webhook_path</code>. Los otros tres son para pasarelas autoalojadas y demos de hardware; <code>maixcam</code> no tiene más autenticación que <code>allow_from</code>.</p>
    <h2 id="models">Un modelo distinto por canal</h2>
    <p>Los bindings envían el tráfico a un agente, y cada agente puede llevar su propio modelo y espacio de trabajo. Las reglas de enrutado están en <a href="/es/docs/architecture/">la página de arquitectura</a>; la referencia completa, con todas las claves y la tabla de problemas, es <a href="https://github.com/nicolasramos/odooclaw/blob/main/odooclaw/docs/CHANNELS.md" rel="noopener">docs/CHANNELS.md</a> en el repositorio.</p>'''),
}

# ------------------------------------------------------------------ models
MDL = {
 "en": dict(title="Choosing and changing the model",
            desc="Which model answers, how to swap the chat model, how to point invoice OCR at another vision model, and how to verify the change.",
            h1="Models",
            lead="Two keys choose the chat model. The vision model belongs to the OCR server. Both are configuration, not code.",
            main='''
    <p>OdooClaw talks to any OpenAI-compatible endpoint. The default is the pair of small OdooClaw models the installer downloads; bring your own and nothing else changes.</p>
    <h2 id="which">Which model answers</h2>
    <p><code>agents.defaults.model_name</code> picks an alias, and <code>model_list</code> says where that alias lives. The part before the slash in <code>model</code> is the protocol; the rest is the id the endpoint expects.</p>
    <div class="code"><div class="code__head"><span class="code__lang">json</span><button class="copy-btn" type="button">Copy</button></div><pre>"agents": { "defaults": { "model_name": "odooclaw-local" } },
"model_list": [
  { "model_name": "odooclaw-local",
    "model": "local/odooclaw-light-1.2b",
    "api_base": "http://127.0.0.1:8082/v1" },
  { "model_name": "gpt-4o",
    "model": "openai/gpt-4o",
    "api_key": "${OPENAI_API_KEY}" }
]</pre></div>
    <h2 id="swap">Changing the chat model</h2>
    <p>Edit <code>model_list</code> or point <code>model_name</code> at another alias, restart the gateway, and verify with a real turn. There is no hot reload.</p>
    <div class="code"><div class="code__head"><span class="code__lang">bash</span><button class="copy-btn" type="button">Copy</button></div><pre><span class="p">$</span> odooclaw status
<span class="p">$</span> odooclaw agent -m "hola"
<span class="p">$</span> curl -s http://127.0.0.1:8082/v1/models</pre></div>
    <p>To test a model without touching the default: <code>odooclaw agent -m "hola" --model &lt;alias&gt;</code>. Two entries with the same <code>model_name</code> are load-balanced round-robin, which is how you spread two keys or two identical servers. <code>agents.defaults.model_fallbacks</code> lists aliases tried in order when the primary fails.</p>
    <p>Providers with defaults built in: OpenAI, Anthropic, DeepSeek, Gemini, Qwen, Moonshot, Groq, OpenRouter, NVIDIA, Cerebras, Volcengine, Zhipu, Mistral, Ollama and vLLM, plus any other OpenAI-compatible endpoint through <code>api_base</code>.</p>
    <h2 id="vision">The vision model</h2>
    <p>Invoice reading is a separate MCP server. Its model is set in that server's environment, not in <code>model_list</code>:</p>
    <div class="code"><div class="code__head"><span class="code__lang">json</span><button class="copy-btn" type="button">Copy</button></div><pre>"ocr-invoice": {
  "enabled": true,
  "command": "python3",
  "args": ["/path/to/skills/ocr-invoice/server.py"],
  "env": {
    "VISION_API_BASE": "http://127.0.0.1:8093/v1",
    "VISION_MODEL": "odooclaw-vision"
  }
}</pre></div>
    <p>Any vision model served over an OpenAI-compatible API works. Changing it does not touch chat, and changing chat does not touch OCR. Restart the gateway after editing: the MCP server reads its environment at start.</p>
    <h2 id="docs">Full reference</h2>
    <p>Every field, the publishing convention for our models and the acceleration flags are in <a href="https://github.com/nicolasramos/odooclaw/blob/main/odooclaw/docs/MODELS.md" rel="noopener">docs/MODELS.md</a>. The tradeoffs between sizes are on <a href="/benchmarks/">the benchmarks page</a>.</p>'''),
 "es": dict(title="Elegir y cambiar el modelo",
            desc="Qué modelo responde, cómo cambiar el modelo de chat, cómo apuntar el OCR a otro modelo de visión y cómo comprobar el cambio.",
            h1="Modelos",
            lead="Dos claves eligen el modelo de chat. El de visión pertenece al servidor de OCR. Los dos son configuración, no código.",
            main='''
    <p>OdooClaw habla con cualquier endpoint compatible con OpenAI. Por defecto usa los dos modelos pequeños que descarga el instalador; si traes el tuyo, nada más cambia.</p>
    <h2 id="which">Qué modelo responde</h2>
    <p><code>agents.defaults.model_name</code> elige un alias, y <code>model_list</code> dice dónde vive. La parte antes de la barra en <code>model</code> es el protocolo; el resto es el identificador que espera el endpoint.</p>
    <div class="code"><div class="code__head"><span class="code__lang">json</span><button class="copy-btn" type="button">Copy</button></div><pre>"agents": { "defaults": { "model_name": "odooclaw-local" } },
"model_list": [
  { "model_name": "odooclaw-local",
    "model": "local/odooclaw-light-1.2b",
    "api_base": "http://127.0.0.1:8082/v1" },
  { "model_name": "gpt-4o",
    "model": "openai/gpt-4o",
    "api_key": "${OPENAI_API_KEY}" }
]</pre></div>
    <h2 id="swap">Cambiar el modelo de chat</h2>
    <p>Edita <code>model_list</code> o apunta <code>model_name</code> a otro alias, reinicia la pasarela y compruébalo con un turno real. No hay recarga en caliente.</p>
    <div class="code"><div class="code__head"><span class="code__lang">bash</span><button class="copy-btn" type="button">Copy</button></div><pre><span class="p">$</span> odooclaw status
<span class="p">$</span> odooclaw agent -m "hola"
<span class="p">$</span> curl -s http://127.0.0.1:8082/v1/models</pre></div>
    <p>Para probar un modelo sin tocar el de por defecto: <code>odooclaw agent -m "hola" --model &lt;alias&gt;</code>. Dos entradas con el mismo <code>model_name</code> se reparten en round-robin, útil para dos claves o dos servidores idénticos. <code>agents.defaults.model_fallbacks</code> lista los alias que se prueban en orden si el principal falla.</p>
    <p>Proveedores con valores por defecto incluidos: OpenAI, Anthropic, DeepSeek, Gemini, Qwen, Moonshot, Groq, OpenRouter, NVIDIA, Cerebras, Volcengine, Zhipu, Mistral, Ollama y vLLM, más cualquier endpoint compatible con OpenAI mediante <code>api_base</code>.</p>
    <h2 id="vision">El modelo de visión</h2>
    <p>La lectura de facturas es un servidor MCP aparte. Su modelo se define en el entorno de ese servidor, no en <code>model_list</code>:</p>
    <div class="code"><div class="code__head"><span class="code__lang">json</span><button class="copy-btn" type="button">Copy</button></div><pre>"ocr-invoice": {
  "enabled": true,
  "command": "python3",
  "args": ["/path/to/skills/ocr-invoice/server.py"],
  "env": {
    "VISION_API_BASE": "http://127.0.0.1:8093/v1",
    "VISION_MODEL": "odooclaw-vision"
  }
}</pre></div>
    <p>Cualquier modelo de visión servido por una API compatible con OpenAI vale. Cambiarlo no afecta al chat, y cambiar el chat no afecta al OCR. Reinicia la pasarela tras editar: el servidor MCP lee su entorno al arrancar.</p>
    <h2 id="docs">Referencia completa</h2>
    <p>Todos los campos, la convención de publicación de nuestros modelos y los flags de aceleración están en <a href="https://github.com/nicolasramos/odooclaw/blob/main/odooclaw/docs/MODELS.md" rel="noopener">docs/MODELS.md</a>. El equilibrio entre tamaños está en <a href="/benchmarks/">la página de rendimiento</a>.</p>'''),
}

# ---------------------------------------------------------------- commands
CMD = {
 "en": dict(title="Command reference",
            desc="Every odooclaw subcommand and flag: gateway, agent, cron, knowledge, skills, session, auth, onboard and migrate, with the daily commands.",
            h1="Commands",
            lead="One binary. Every subcommand reads the same config and the same workspace.",
            main='''
    <p>The configuration is <code>$ODOOCLAW_HOME/config.json</code>, or <code>~/.odooclaw/config.json</code> when the variable is unset. The same home holds the workspace, memory and knowledge base, so commands and the gateway always agree.</p>
    <h2 id="table">The commands</h2>
    <table>
      <thead><tr><th>Command</th><th>What it does</th></tr></thead>
      <tbody>
        <tr><td><code>onboard</code></td><td>Creates the config and workspace on first run</td></tr>
        <tr><td><code>gateway</code></td><td>Runs the process: channels, webhooks, cron, agent</td></tr>
        <tr><td><code>agent</code></td><td>Talks to the agent from the terminal</td></tr>
        <tr><td><code>status</code></td><td>Version, config path, workspace, default model</td></tr>
        <tr><td><code>cron</code></td><td>Scheduled agent jobs</td></tr>
        <tr><td><code>knowledge</code></td><td>Knowledge base: add, index, search, list</td></tr>
        <tr><td><code>skills</code></td><td>List, search, install and remove skills</td></tr>
        <tr><td><code>session</code></td><td>Inspect sessions without running the agent</td></tr>
        <tr><td><code>auth</code></td><td>OAuth login/logout and available models</td></tr>
        <tr><td><code>migrate</code></td><td>Imports an existing <code>*claw</code> install</td></tr>
      </tbody>
    </table>
    <h2 id="daily">The ones you use daily</h2>
    <div class="code"><div class="code__head"><span class="code__lang">bash</span><button class="copy-btn" type="button">Copy</button></div><pre><span class="p">$</span> odooclaw gateway                 # run it
<span class="p">$</span> odooclaw gateway --debug         # verbose logs
<span class="p">$</span> odooclaw agent -m "hola"         # one turn
<span class="p">$</span> odooclaw agent -m "hola" --model odooclaw-local
<span class="p">$</span> odooclaw status
<span class="p">$</span> odooclaw cron list
<span class="p">$</span> odooclaw knowledge search "factura rectificativa"
<span class="p">$</span> odooclaw session list --user 42</pre></div>
    <h2 id="cron">A scheduled job</h2>
    <div class="code"><div class="code__head"><span class="code__lang">bash</span><button class="copy-btn" type="button">Copy</button></div><pre><span class="p">$</span> odooclaw cron add --name "impagos\\
    --message "resume las facturas vencidas" --every 1800
<span class="p">$</span> odooclaw cron add -n "resumen" -m "resumen del día\\
    -c "0 9 * * *" -d --channel telegram --to 123456789</pre></div>
    <h2 id="flags">Every flag</h2>
    <p>The full reference, flag by flag, is <a href="https://github.com/nicolasramos/odooclaw/blob/main/odooclaw/docs/COMMANDS.md" rel="noopener">docs/COMMANDS.md</a>. <code>odooclaw &lt;command&gt; --help</code> prints the same from the binary.</p>'''),
 "es": dict(title="Referencia de comandos",
            desc="Todos los subcomandos y flags de odooclaw: gateway, agent, cron, knowledge, skills, session, auth, onboard y migrate, con los de cada día.",
            h1="Comandos",
            lead="Un binario. Todos los subcomandos leen la misma configuración y el mismo espacio de trabajo.",
            main='''
    <p>La configuración es <code>$ODOOCLAW_HOME/config.json</code>, o <code>~/.odooclaw/config.json</code> si la variable no está definida. Ese mismo directorio guarda el espacio de trabajo, la memoria y la base de conocimiento, así que comandos y pasarela siempre coinciden.</p>
    <h2 id="table">Los comandos</h2>
    <table>
      <thead><tr><th>Comando</th><th>Qué hace</th></tr></thead>
      <tbody>
        <tr><td><code>onboard</code></td><td>Crea la configuración y el espacio de trabajo en el primer arranque</td></tr>
        <tr><td><code>gateway</code></td><td>Ejecuta el proceso: canales, webhooks, cron, agente</td></tr>
        <tr><td><code>agent</code></td><td>Habla con el agente desde la terminal</td></tr>
        <tr><td><code>status</code></td><td>Versión, ruta de config, espacio de trabajo, modelo por defecto</td></tr>
        <tr><td><code>cron</code></td><td>Tareas programadas del agente</td></tr>
        <tr><td><code>knowledge</code></td><td>Base de conocimiento: add, index, search, list</td></tr>
        <tr><td><code>skills</code></td><td>Listar, buscar, instalar y quitar skills</td></tr>
        <tr><td><code>session</code></td><td>Inspeccionar sesiones sin ejecutar el agente</td></tr>
        <tr><td><code>auth</code></td><td>Login/logout OAuth y modelos disponibles</td></tr>
        <tr><td><code>migrate</code></td><td>Importa una instalación existente de <code>*claw</code></td></tr>
      </tbody>
    </table>
    <h2 id="daily">Los de cada día</h2>
    <div class="code"><div class="code__head"><span class="code__lang">bash</span><button class="copy-btn" type="button">Copy</button></div><pre><span class="p">$</span> odooclaw gateway                 # arrancarlo
<span class="p">$</span> odooclaw gateway --debug         # logs detallados
<span class="p">$</span> odooclaw agent -m "hola"         # un turno
<span class="p">$</span> odooclaw agent -m "hola" --model odooclaw-local
<span class="p">$</span> odooclaw status
<span class="p">$</span> odooclaw cron list
<span class="p">$</span> odooclaw knowledge search "factura rectificativa"
<span class="p">$</span> odooclaw session list --user 42</pre></div>
    <h2 id="cron">Una tarea programada</h2>
    <div class="code"><div class="code__head"><span class="code__lang">bash</span><button class="copy-btn" type="button">Copy</button></div><pre><span class="p">$</span> odooclaw cron add --name "impagos\\
    --message "resume las facturas vencidas" --every 1800
<span class="p">$</span> odooclaw cron add -n "resumen" -m "resumen del día\\
    -c "0 9 * * *" -d --channel telegram --to 123456789</pre></div>
    <h2 id="flags">Todos los flags</h2>
    <p>La referencia completa, flag a flag, es <a href="https://github.com/nicolasramos/odooclaw/blob/main/odooclaw/docs/COMMANDS.md" rel="noopener">docs/COMMANDS.md</a>. <code>odooclaw &lt;comando&gt; --help</code> imprime lo mismo desde el binario.</p>'''),
}

# --------------------------------------------------------------- operations
OPS = {
 "en": dict(title="Run, update and back up OdooClaw",
            desc="Start and stop the gateway with systemd or Docker, check health, update without losing your config, and back up the one directory that matters.",
            h1="Running and operating",
            lead="One process, one directory to back up, two endpoints to watch.",
            main='''
    <p>The gateway is a single long-lived process. Start it, restart it after a config change, and keep it alive with systemd or Docker. Everything it writes lives under <code>$ODOOCLAW_HOME</code>.</p>
    <h2 id="start">Start and stop</h2>
    <div class="code"><div class="code__head"><span class="code__lang">bash</span><button class="copy-btn" type="button">Copy</button></div><pre><span class="p">$</span> odooclaw gateway          # foreground
<span class="p">$</span> odooclaw gateway --debug  # verbose
<span class="p"># Ctrl+C or SIGTERM stops it cleanly</pre></div>
    <h2 id="health">Is it alive?</h2>
    <p><code>/ready</code> says whether startup finished (channels up, webhooks listening); <code>/health</code> reports the process and its checks. Use <code>/ready</code> for probes and <code>/health</code> when a human is looking.</p>
    <div class="code"><div class="code__head"><span class="code__lang">bash</span><button class="copy-btn" type="button">Copy</button></div><pre><span class="p">$</span> curl -s http://127.0.0.1:18790/ready
<span class="p">$</span> curl -s http://127.0.0.1:18790/health</pre></div>
    <h2 id="systemd">Under systemd</h2>
    <div class="code"><div class="code__head"><span class="code__lang">ini</span><button class="copy-btn" type="button">Copy</button></div><pre>[Service]
User=odooclaw
Environment=ODOOCLAW_HOME=/opt/odooclaw
ExecStart=/opt/odooclaw/build/odooclaw gateway
Restart=on-failure
RestartSec=5</pre></div>
    <p><code>Restart=on-failure</code>, not <code>always</code>: a clean exit from a bad command should not loop. Logs go to the journal (<code>journalctl -u odooclaw -f</code>).</p>
    <h2 id="docker">Under Docker</h2>
    <p>The repository ships a compose file with two profiles, <code>gateway</code> and <code>agent</code>, mounting <code>./data</code> on <code>/root/.odooclaw</code>. On an empty volume the entrypoint runs <code>onboard</code> once; edit the config it writes and start the service again.</p>
    <h2 id="update">Update without losing your edits</h2>
    <p>Use the safe updater, not a bare <code>git pull</code>:</p>
    <div class="code"><div class="code__head"><span class="code__lang">bash</span><button class="copy-btn" type="button">Copy</button></div><pre><span class="p">$</span> ./scripts/update-odooclaw.sh --dry-run
<span class="p">$</span> ./scripts/update-odooclaw.sh
<span class="p">$</span> make build && systemctl restart odooclaw</pre></div>
    <p>It never touches <code>workspace/**</code>, <code>config/**</code> or <code>.env*</code>, so instructions, skills and credentials survive. Roll back by checking out the previous tag and rebuilding.</p>
    <h2 id="backup">Back up one directory</h2>
    <p><code>config.json</code> plus <code>workspace/</code> is the whole state: instructions, skills, memory and the knowledge base. Stop the gateway, tar the home, done. Restore it on the new machine and check <code>odooclaw status</code> and <code>/ready</code>.</p>
    <p>The full guide, including the common-operations table, is <a href="https://github.com/nicolasramos/odooclaw/blob/main/odooclaw/docs/OPERATIONS.md" rel="noopener">docs/OPERATIONS.md</a>.</p>'''),
 "es": dict(title="Ejecutar, actualizar y respaldar OdooClaw",
            desc="Arranca y para la pasarela con systemd o Docker, comprueba la salud, actualiza sin perder tu configuración y respalda el único directorio que importa.",
            h1="Ejecución y operación",
            lead="Un proceso, un directorio que respaldar, dos endpoints que vigilar.",
            main='''
    <p>La pasarela es un único proceso de larga duración. Arráncala, reiníciala tras cada cambio de configuración y mantenla viva con systemd o Docker. Todo lo que escribe vive bajo <code>$ODOOCLAW_HOME</code>.</p>
    <h2 id="start">Arrancar y parar</h2>
    <div class="code"><div class="code__head"><span class="code__lang">bash</span><button class="copy-btn" type="button">Copy</button></div><pre><span class="p">$</span> odooclaw gateway          # en primer plano
<span class="p">$</span> odooclaw gateway --debug  # con detalle
<span class="p"># Ctrl+C o SIGTERM la paran de forma limpia</pre></div>
    <h2 id="health">¿Está viva?</h2>
    <p><code>/ready</code> dice si terminó el arranque (canales arriba, webhooks escuchando); <code>/health</code> informa del proceso y sus comprobaciones. Usa <code>/ready</code> para sondas y <code>/health</code> cuando lo mira una persona.</p>
    <div class="code"><div class="code__head"><span class="code__lang">bash</span><button class="copy-btn" type="button">Copy</button></div><pre><span class="p">$</span> curl -s http://127.0.0.1:18790/ready
<span class="p">$</span> curl -s http://127.0.0.1:18790/health</pre></div>
    <h2 id="systemd">Con systemd</h2>
    <div class="code"><div class="code__head"><span class="code__lang">ini</span><button class="copy-btn" type="button">Copy</button></div><pre>[Service]
User=odooclaw
Environment=ODOOCLAW_HOME=/opt/odooclaw
ExecStart=/opt/odooclaw/build/odooclaw gateway
Restart=on-failure
RestartSec=5</pre></div>
    <p><code>Restart=on-failure</code>, no <code>always</code>: una salida limpia de un comando mal escrito no debe entrar en bucle. Los logs van al journal (<code>journalctl -u odooclaw -f</code>).</p>
    <h2 id="docker">Con Docker</h2>
    <p>El repositorio trae un compose con dos perfiles, <code>gateway</code> y <code>agent</code>, que monta <code>./data</code> en <code>/root/.odooclaw</code>. Con el volumen vacío el entrypoint ejecuta <code>onboard</code> una vez; edita la configuración que escribe y arranca el servicio de nuevo.</p>
    <h2 id="update">Actualizar sin perder tus cambios</h2>
    <p>Usa el actualizador seguro, no un <code>git pull</code> a pelo:</p>
    <div class="code"><div class="code__head"><span class="code__lang">bash</span><button class="copy-btn" type="button">Copy</button></div><pre><span class="p">$</span> ./scripts/update-odooclaw.sh --dry-run
<span class="p">$</span> ./scripts/update-odooclaw.sh
<span class="p">$</span> make build && systemctl restart odooclaw</pre></div>
    <p>Nunca toca <code>workspace/**</code>, <code>config/**</code> ni <code>.env*</code>, así que instrucciones, skills y credenciales sobreviven. Para volver atrás, haz checkout de la etiqueta anterior y recompila.</p>
    <h2 id="backup">Respaldar un solo directorio</h2>
    <p><code>config.json</code> más <code>workspace/</code> es todo el estado: instrucciones, skills, memoria y base de conocimiento. Para la pasarela, empaqueta el home y listo. Restáuralo en la máquina nueva y comprueba <code>odooclaw status</code> y <code>/ready</code>.</p>
    <p>La guía completa, con la tabla de operaciones habituales, es <a href="https://github.com/nicolasramos/odooclaw/blob/main/odooclaw/docs/OPERATIONS.md" rel="noopener">docs/OPERATIONS.md</a>.</p>'''),
}

# ------------------------------------------------------- config reference
CFR = {
 "en": dict(title="Configuration reference: every key",
            desc="The complete config.json map: agents, bindings, channels, model_list, gateway, tools, skills, heartbeat, devices and voice, with defaults.",
            h1="Configuration reference",
            lead="Every section of config.json, what each key does, and the environment variable that overrides it. Defaults come from config.example.json and onboard.",
            main='''
    <p>The file is <code>$ODOOCLAW_HOME/config.json</code>, or <code>~/.odooclaw/config.json</code>. Any key can be overridden by an environment variable built as <code>ODOOCLAW_&lt;SECTION&gt;_&lt;KEY&gt;</code>, for example <code>ODOOCLAW_GATEWAY_PORT</code> or <code>ODOOCLAW_CHANNELS_TELEGRAM_TOKEN</code>. Environment wins over the file.</p>
    <h2 id="agents"><code>agents</code></h2>
    <table>
      <thead><tr><th>Key</th><th>Default</th><th>What it does</th></tr></thead>
      <tbody>
        <tr><td><code>defaults.workspace</code></td><td><code>~/.odooclaw/workspace</code></td><td>Instructions, skills, memory and knowledge live here.</td></tr>
        <tr><td><code>defaults.model_name</code></td><td>alias in <code>model_list</code></td><td>Which model answers. See <a href="/docs/models/">Models</a>.</td></tr>
        <tr><td><code>defaults.model_fallbacks</code></td><td><code>[]</code></td><td>Aliases tried, in order, when the primary fails.</td></tr>
        <tr><td><code>defaults.max_tokens</code></td><td>8192</td><td>Answer budget per turn.</td></tr>
        <tr><td><code>defaults.temperature</code></td><td>0.7</td><td>Sampling temperature.</td></tr>
        <tr><td><code>defaults.max_tool_iterations</code></td><td>20</td><td>Tool round-trips allowed in one turn before it stops.</td></tr>
        <tr><td><code>defaults.context_window_tokens</code></td><td>800000</td><td>Context budget used for trimming.</td></tr>
        <tr><td><code>defaults.tool_result_max_chars</code></td><td>4000</td><td>Tool output is truncated to this before it enters the prompt.</td></tr>
        <tr><td><code>defaults.restrict_to_workspace</code></td><td>true</td><td>File tools cannot leave the workspace.</td></tr>
        <tr><td><code>defaults.allow_read_outside_workspace</code></td><td>false</td><td>Allows reads outside it while keeping writes inside.</td></tr>
        <tr><td><code>defaults.image_model</code></td><td>empty</td><td>Optional image model alias, with <code>image_model_fallbacks</code>.</td></tr>
        <tr><td><code>list[]</code></td><td><code>[]</code></td><td>Extra agents: <code>id</code>, <code>default</code>, <code>workspace</code>, <code>model_name</code>, <code>subagents</code>. See <a href="/docs/agents/">Agents and routing</a>.</td></tr>
      </tbody>
    </table>
    <h2 id="session"><code>session</code></h2>
    <p><code>dm_scope</code> (default <code>per-channel-peer</code>) decides how direct messages are isolated; <code>identity_links</code> maps several platform IDs to one person, so a Telegram ID and an Odoo user share one identity when you say so.</p>
    <h2 id="channels"><code>channels</code></h2>
    <p>Fifteen blocks: <code>odoo</code>, <code>telegram</code>, <code>discord</code>, <code>slack</code>, <code>whatsapp</code>, <code>wecom</code>, <code>wecom_app</code>, <code>wecom_aibot</code>, <code>feishu</code>, <code>dingtalk</code>, <code>line</code>, <code>qq</code>, <code>onebot</code>, <code>maixcam</code> and <code>pico</code>. Keys per channel are on <a href="/docs/channels/">Channels</a>.</p>
    <h2 id="models"><code>model_list</code> and <code>providers</code></h2>
    <p><code>model_list</code> is the source of truth. A legacy <code>providers</code> block is converted into <code>model_list</code> at startup when <code>model_list</code> is empty. See <a href="/docs/models/">Models</a>.</p>
    <h2 id="gateway"><code>gateway</code></h2>
    <table>
      <thead><tr><th>Key</th><th>Default</th><th>What it does</th></tr></thead>
      <tbody>
        <tr><td><code>host</code></td><td>0.0.0.0</td><td>Bind address for the gateway and its webhooks.</td></tr>
        <tr><td><code>port</code></td><td>18790</td><td>Port for <code>/health</code>, <code>/ready</code>, <code>/webhook/odoo</code> and the rest.</td></tr>
        <tr><td><code>tls.enabled</code></td><td>false</td><td>Serve HTTPS directly; needs <code>cert_file</code> and <code>key_file</code>.</td></tr>
      </tbody>
    </table>
    <h2 id="tools"><code>tools</code></h2>
    <table>
      <thead><tr><th>Group</th><th>Keys</th></tr></thead>
      <tbody>
        <tr><td><code>web</code></td><td><code>brave</code>, <code>tavily</code>, <code>duckduckgo</code>, <code>perplexity</code>, <code>proxy</code>, <code>fetch_limit_bytes</code></td></tr>
        <tr><td><code>exec</code></td><td><code>enable_deny_patterns</code>, <code>custom_deny_patterns</code>, <code>custom_allow_patterns</code></td></tr>
        <tr><td><code>selection</code></td><td><code>mode</code> (<code>dynamic</code>|<code>all</code>), <code>max_tools</code> (14), <code>always</code>, <code>areas</code></td></tr>
        <tr><td><code>claims</code></td><td><code>guard</code>, <code>steering</code> (both on unless set to false)</td></tr>
        <tr><td><code>history</code></td><td><code>max_messages</code> (40; negative removes the cap)</td></tr>
        <tr><td><code>media_cleanup</code></td><td><code>enabled</code>, <code>max_age_minutes</code>, <code>interval_minutes</code></td></tr>
        <tr><td><code>mcp</code></td><td><code>enabled</code> and <code>servers</code>: per server <code>enabled</code>, <code>command</code>, <code>args</code>, <code>env</code>, <code>env_file</code>, <code>type</code> (<code>stdio</code>|<code>sse</code>|<code>http</code>), <code>url</code>, <code>headers</code></td></tr>
        <tr><td><code>skills</code></td><td><code>registries.clawhub</code>, <code>max_concurrent_searches</code>, <code>search_cache</code>, <code>self_improvement</code></td></tr>
        <tr><td><code>cron</code></td><td><code>exec_timeout_minutes</code> (0 = no timeout)</td></tr>
        <tr><td><code>allow_read_paths</code> / <code>allow_write_paths</code></td><td>Extra paths for the file tools beyond the workspace.</td></tr>
      </tbody>
    </table>
    <p>The behaviour behind these groups is on <a href="/docs/tools-config/">Tools configuration</a>.</p>
    <h2 id="skills"><code>skills</code></h2>
    <p><code>registries.clawhub</code> points skill search at a registry, and <code>self_improvement</code> has <code>enabled</code>, <code>mode</code> (<code>auto</code>|<code>propose</code>), <code>steering</code> and <code>promote_on_session_close</code>. See <a href="/docs/skills/">Skills</a>.</p>
    <h2 id="other">The rest</h2>
    <table>
      <thead><tr><th>Section</th><th>Keys</th></tr></thead>
      <tbody>
        <tr><td><code>bindings</code></td><td>Array of <code>{agent_id, match{channel, account_id, peer{kind,id}, guild_id, team_id}}</code></td></tr>
        <tr><td><code>engram</code></td><td><code>enabled</code>, <code>mcp_server</code> (strategic memory through an MCP server)</td></tr>
        <tr><td><code>heartbeat</code></td><td><code>enabled</code>, <code>interval</code> in minutes (minimum 5)</td></tr>
        <tr><td><code>devices</code></td><td><code>enabled</code>, <code>monitor_usb</code></td></tr>
        <tr><td><code>voice</code></td><td><code>stt</code>: <code>provider</code>, <code>base_url</code>, <code>model</code>, <code>api_key</code>, <code>language</code>; <code>tts</code>: plus <code>voice</code>, <code>format</code></td></tr>
        <tr><td><code>multimodel</code></td><td>Classifier and router endpoints. Present in the schema; the runtime does not read it in this release.</td></tr>
      </tbody>
    </table>
    <p>For the annotated template itself, open <a href="https://github.com/nicolasramos/odooclaw/blob/main/odooclaw/config/config.example.json" rel="noopener"><code>config.example.json</code></a>.</p>'''),
}

# ------------------------------------------------------------------ agents
AGT = {
 "en": dict(title="Agents, bindings and sessions",
            desc="Run several agents in one gateway: separate workspaces and models, route by channel or record with bindings, and understand session scope.",
            h1="Agents and routing",
            lead="One gateway can host several agents: each with its own workspace, instructions and model. Bindings decide who answers.",
            main='''
    <p>By default there is one agent. <code>agents.list</code> adds more, each with its own workspace, which means its own <code>AGENTS.md</code>, skills and memory. The default agent handles everything no binding matches.</p>
    <div class="code"><div class="code__head"><span class="code__lang">json</span><button class="copy-btn" type="button">Copy</button></div><pre>"agents": {
  "defaults": { "workspace": "~/.odooclaw/workspace", "model_name": "odooclaw-local" },
  "list": [
    { "id": "main", "default": true, "workspace": "~/.odooclaw/workspace" },
    { "id": "crm", "workspace": "~/.odooclaw/workspace-crm" },
    { "id": "finance", "workspace": "~/.odooclaw/workspace-finance",
      "model_name": "claude-sonnet-4-6" }
  ]
}</pre></div>
    <h2 id="bindings">Bindings</h2>
    <p>A binding maps traffic to an agent by channel, account, peer or guild. Routing priority: peer, parent peer, guild, team, account, channel wildcard, default agent.</p>
    <div class="code"><div class="code__head"><span class="code__lang">json</span><button class="copy-btn" type="button">Copy</button></div><pre>"bindings": [
  { "agent_id": "crm",
    "match": { "channel": "odoo", "peer": { "kind": "group", "id": "crm.lead_*" } } },
  { "agent_id": "finance",
    "match": { "channel": "odoo", "peer": { "kind": "group", "id": "account.move_*" } } },
  { "agent_id": "support", "match": { "channel": "telegram" } }
]</pre></div>
    <p>In the Odoo channel the peer is <code>{model}_{record_id}</code>, and a <code>*</code> suffix matches every record of a model. Direct messages are <code>peer.kind = "direct"</code> with the user ID.</p>
    <h2 id="subagents">Sub-agents</h2>
    <p>An agent can delegate to another with the <code>spawn</code> tool. <code>subagents.allow_agents</code> lists who it may call; empty means none.</p>
    <h2 id="sessions">Sessions</h2>
    <p><code>session.dm_scope</code> decides how a direct message is keyed (default <code>per-channel-peer</code>), and <code>session.identity_links</code> merges several platform identities into one person. Inspect what exists with the CLI:</p>
    <div class="code"><div class="code__head"><span class="code__lang">bash</span><button class="copy-btn" type="button">Copy</button></div><pre><span class="p">$</span> odooclaw session list
<span class="p">$</span> odooclaw session list --user 42
<span class="p">$</span> odooclaw session show &lt;session-id&gt;</pre></div>
    <p>Each session keeps its identity, channel, last message, the skills in play and the changes it made. Memory is per workspace, so two agents never share a conversation.</p>'''),
}

# ------------------------------------------------------------------ skills
SKL = {
 "en": dict(title="Skills: installing and extending",
            desc="The skills framework inherited from PicoClaw: the builtin catalogue, installing from GitHub or a registry, and the self-improvement loop.",
            h1="Skills",
            lead="A skill is a folder with SKILL.md. The model sees an index, loads a body only when a turn needs it, and can write new ones.",
            main='''
    <p>Skills live in <code>&lt;workspace&gt;/skills/&lt;name&gt;/SKILL.md</code>. The prompt carries a compact index; the full instructions are read on demand, so a large catalogue costs little context.</p>
    <h2 id="builtin">Builtin skills</h2>
    <table>
      <thead><tr><th>Skill</th><th>What it covers</th></tr></thead>
      <tbody>
        <tr><td><code>odoo-mcp</code></td><td>The Odoo tool server: records, accounting, stock, sales, projects, views.</td></tr>
        <tr><td><code>ocr-invoice</code></td><td>Invoice and document reading, with the review path.</td></tr>
        <tr><td><code>whisper-stt</code></td><td>Speech to text for voice notes.</td></tr>
        <tr><td><code>edge-tts</code></td><td>Text to speech for voice replies.</td></tr>
        <tr><td><code>rlm-utils</code>, <code>rlm-kernel</code></td><td>Long-context work: partitioning, aggregation, a persistent Python kernel.</td></tr>
        <tr><td><code>skill-creator</code></td><td>Writing a new skill in the expected shape.</td></tr>
        <tr><td><code>github</code>, <code>tmux</code>, <code>weather</code>, <code>summarize</code>, <code>hardware</code></td><td>Everyday tooling that ships with the workspace.</td></tr>
      </tbody>
    </table>
    <h2 id="cli">Managing skills</h2>
    <div class="code"><div class="code__head"><span class="code__lang">bash</span><button class="copy-btn" type="button">Copy</button></div><pre><span class="p">$</span> odooclaw skills list
<span class="p">$</span> odooclaw skills show &lt;name&gt;
<span class="p">$</span> odooclaw skills search "invoice"
<span class="p">$</span> odooclaw skills install owner/repo/skill
<span class="p">$</span> odooclaw skills install --registry clawhub github
<span class="p">$</span> odooclaw skills list-builtin
<span class="p">$</span> odooclaw skills install-builtin
<span class="p">$</span> odooclaw skills remove &lt;name&gt;</pre></div>
    <p><code>tools.skills.registries.clawhub</code> points search and install at the registry; <code>max_concurrent_searches</code> and <code>search_cache</code> tune it.</p>
    <h2 id="improve">Self-improvement</h2>
    <p>The agent can write and patch its own skills, under <code>tools.skills.self_improvement</code>:</p>
    <table>
      <thead><tr><th>Key</th><th>Default</th><th>Meaning</th></tr></thead>
      <tbody>
        <tr><td><code>enabled</code></td><td>true</td><td>Turns the skill tools and the learned-skills index on.</td></tr>
        <tr><td><code>mode</code></td><td><code>auto</code></td><td><code>auto</code> publishes immediately; <code>propose</code> stores drafts that stay out of the index until promoted.</td></tr>
        <tr><td><code>steering</code></td><td>true</td><td>Keeps the skill tools in front of the model when they matter.</td></tr>
        <tr><td><code>promote_on_session_close</code></td><td>true</td><td>Closing a session may turn its procedure into a proposed skill.</td></tr>
      </tbody>
    </table>
    <p>Rollback is a file: skills are plain directories, versioned however you version the workspace.</p>'''),
}

# --------------------------------------------------------------- scheduling
SCH = {
 "en": dict(title="Scheduled jobs and heartbeat",
            desc="Cron jobs that send a prompt to the agent on a timer, the heartbeat loop, and how both differ from proactive assistance.",
            h1="Scheduling",
            lead="Two clocks: cron jobs with a message and an optional delivery, and a heartbeat that wakes the agent on an interval.",
            main='''
    <p>Scheduling is part of the gateway. Jobs survive restarts because they are stored with the workspace, and they run whether or not someone is chatting.</p>
    <h2 id="cron">Cron jobs</h2>
    <div class="code"><div class="code__head"><span class="code__lang">bash</span><button class="copy-btn" type="button">Copy</button></div><pre><span class="p">$</span> odooclaw cron add --name "impagos" \\
    --message "resume las facturas vencidas" --every 1800
<span class="p">$</span> odooclaw cron add -n "resumen" -m "resumen del día" \\
    -c "0 9 * * *" -d --channel telegram --to 123456789
<span class="p">$</span> odooclaw cron list
<span class="p">$</span> odooclaw cron disable &lt;id&gt;
<span class="p">$</span> odooclaw cron enable &lt;id&gt;
<span class="p">$</span> odooclaw cron remove &lt;id&gt;</pre></div>
    <p><code>--every</code> is seconds; <code>--cron</code> is a five-field expression. Without <code>--deliver</code> the answer stays in the job record; with it, the answer goes to the named channel and recipient. A job that runs a tool honours <code>tools.cron.exec_timeout_minutes</code> (0 means no timeout, so set one).</p>
    <h2 id="heartbeat">Heartbeat</h2>
    <p><code>heartbeat.enabled</code> with <code>heartbeat.interval</code> (minutes, minimum 5) wakes the agent on a timer. Heartbeats run with <b>no conversation history</b>: each one is independent, so it cannot pollute a user thread. That makes it the right clock for "check something and tell me only if it changed".</p>
    <h2 id="proactive">How this differs from proactive assistance</h2>
    <p>Proactive assistance reacts to Odoo events (a record stuck, a form about to lose work) and is off by default. Cron and heartbeat are timers you configure. None of the three shares context with the others by design.</p>'''),
}

# ------------------------------------------------------------- tools config
TCF = {
 "en": dict(title="Tools configuration",
            desc="Web search, shell denylist, dynamic tool selection, claims guard, history limits, media cleanup and MCP servers: the switches behind the tools.",
            h1="Tools configuration",
            lead="The tool catalogue is the what. This page is the how: which search backend, which shell commands, how many schemas reach the model.",
            main='''
    <p>Everything under <code>tools</code> in <code>config.json</code>. The catalogue itself is on <a href="/docs/tools/">the tools page</a>; the MCP transport is on <a href="/docs/mcp/">the MCP page</a>.</p>
    <h2 id="web">Web search</h2>
    <p>Four backends, each with <code>enabled</code>, <code>api_key</code> and <code>max_results</code>: <code>brave</code>, <code>tavily</code>, <code>duckduckgo</code> (no key) and <code>perplexity</code>. <code>tools.web.proxy</code> routes fetches; <code>fetch_limit_bytes</code> caps a page.</p>
    <h2 id="exec">Shell</h2>
    <p><code>exec.enable_deny_patterns</code> keeps the built-in destructive-command denylist on. <code>custom_deny_patterns</code> adds your own, and <code>custom_allow_patterns</code> carves exceptions. This is a guardrail, not a sandbox: the real isolation is the OS user the gateway runs as.</p>
    <h2 id="selection">Tool selection</h2>
    <p>With 130+ tools, sending every schema wastes context. <code>selection.mode</code> is <code>dynamic</code> by default: a short list per turn. <code>max_tools</code> (14) caps it, <code>always</code> pins names that must never drop, and <code>areas</code> filters by functional area (accounting, sales, inventory) when set. <code>all</code> restores the legacy behaviour.</p>
    <h2 id="claims">Claims guard</h2>
    <p><code>claims.guard</code> blocks an answer that asserts a result the tools did not produce. <code>claims.steering</code> keeps one narrative per session once the session has activity. Both default to on; set them to <code>false</code> deliberately, not by accident.</p>
    <h2 id="history">History and media</h2>
    <p><code>history.max_messages</code> caps the messages sent to the model per request (40 by default, system prompt excluded; a negative value removes the cap). <code>media_cleanup</code> deletes downloaded media after <code>max_age_minutes</code>, checked every <code>interval_minutes</code>.</p>
    <h2 id="mcp">MCP servers</h2>
    <div class="code"><div class="code__head"><span class="code__lang">json</span><button class="copy-btn" type="button">Copy</button></div><pre>"mcp": {
  "enabled": true,
  "servers": {
    "mi-servidor": { "enabled": true, "command": "python3",
      "args": ["server.py"], "env": { "TOKEN": "..." } },
    "remoto": { "enabled": true, "type": "http",
      "url": "https://example.com/mcp", "headers": { "X-Key": "..." } }
  }
}</pre></div>
    <p><code>command</code> with <code>args</code> and <code>env</code> is stdio; <code>url</code> with <code>type</code> <code>sse</code> or <code>http</code> is remote. <code>env_file</code> loads variables from disk when you do not want them in the JSON. Every server starts as a child of the gateway and inherits the environment at start, so restart after editing.</p>
    <h2 id="paths">File paths</h2>
    <p><code>allow_read_paths</code> and <code>allow_write_paths</code> add directories beyond the workspace. Keep them narrow: with <code>agents.defaults.restrict_to_workspace</code> on, this list is the only way out.</p>'''),
}

# ---------------------------------------------------------------- launcher
LCH = {
 "en": dict(title="The launcher: edit config in a browser",
            desc="OdooClaw Launcher edits config.json, models and channels in a local web UI on port 18800, with provider login. Marked temporary by the project.",
            h1="Launcher",
            lead="A local web UI for the config file, useful the first day and for channel forms. It is explicitly temporary.",
            main='''
    <p>The launcher is a separate binary that serves a settings UI: model cards, channel forms for the supported channels, a raw JSON editor and provider login (OpenAI device code, Anthropic token, Antigravity browser OAuth).</p>
    <div class="code"><div class="code__head"><span class="code__lang">bash</span><button class="copy-btn" type="button">Copy</button></div><pre><span class="p">$</span> go build -o odooclaw-launcher ./cmd/odooclaw-launcher/
<span class="p">$</span> ./odooclaw-launcher                 # ~/.odooclaw/config.json
<span class="p">$</span> ./odooclaw-launcher ./config.json
<span class="p">$</span> ./odooclaw-launcher -public          # listen on 0.0.0.0</pre></div>
    <p>Open <code>http://localhost:18800</code>. The HTTP API is small: <code>GET /api/config</code> returns the file and its path, <code>PUT /api/config</code> writes a complete config object back.</p>
    <div class="callout callout--neutral"><svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><circle cx="8" cy="8" r="6.5" stroke="currentColor" stroke-width="1.3"/><path d="M8 7v4M8 5h.01" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg><div>The repository labels the launcher a temporary solution, to be replaced by a complete web service; its APIs are not stable. For production, edit <code>config.json</code> and restart the gateway.</div></div>
    <p><code>-public</code> exposes the editor on every interface, and the editor can read and write credentials. Use it on localhost only, or behind a network you trust.</p>'''),
}

# ------------------------------------------------------------ troubleshooting
TRS = dict(
title="OdooClaw troubleshooting",
desc="The failures people actually hit after an install: no reply in Discuss, the module cannot reach the gateway, the model will not load, and slow answers.",
h1="Troubleshooting",
lead="Four situations cover most of the reports. Work them in order: gateway first, then the module, then the model.",
main='''
    <h2 id="no-reply">Odoo mentions the bot and nothing answers</h2>
    <ol>
      <li>Is the gateway up? <code>curl http://localhost:PORT/health</code> against the port the installer printed. A healthy answer lists the loaded models.</li>
      <li>Is the bot user active in Odoo? An archived bot user silently swallows mentions.</li>
      <li>Does the module point at the right gateway URL and token? The channel settings hold both; a typo there is the single most common cause.</li>
      <li>Check the gateway log for the incoming webhook. If the request never arrives, the problem is the URL, the token or the network between the two.</li>
    </ol>
    <h2 id="unreachable">The module cannot reach the gateway</h2>
    <p>From the Odoo server, curl the gateway health endpoint. If it fails: same host? same Docker network? firewall between them? TLS mixed with a plain http URL? The module logs the exact URL it tried, so compare it character by character.</p>
    <h2 id="model-load">The model will not load</h2>
    <ul>
      <li><b>Out of memory.</b> The Light model runs in a couple of GB; if the box is tight, close what competes with it or move the gateway to its own machine. The log says which allocation failed.</li>
      <li><b>Missing files.</b> The installer downloads the models once. If the download was interrupted, re-run the installer; it resumes and verifies.</li>
      <li><b>Wrong endpoint.</b> If you pointed the config at your own model server, curl that endpoint directly with a tiny chat request before blaming OdooClaw.</li>
    </ul>
    <h2 id="slow">Answers are slow</h2>
    <p>Compare against the measured ladder: 20 tok/s on a 1 vCPU VPS is normal, not broken. Slower than the table usually means CPU contention or a model larger than the hardware. <a href="/benchmarks/">The benchmarks page</a> shows what each class of machine should give you.</p>
    <h2 id="wrong">The answer is wrong</h2>
    <p>Read the tool-call line in the chat and the matching entry in the gateway log. Three suspects, and the log separates them: the model chose the wrong tool, the tool returned what the data really says, or the question needed permissions the user does not have. If the tool returned wrong data, that is an Odoo data question, and the assistant just held up a mirror.</p>
    <h2 id="escalate">Still stuck</h2>
    <p>Open a <a href="https://github.com/nicolasramos/odooclaw/issues" data-outbound>GitHub issue</a> with the gateway log lines for one failing turn and your Odoo version. Security issues go to the <a href="/docs/security/disclosure/">disclosure address</a> instead, never a public issue.</p>''',
)

# ------------------------------------------------------------------------ OCR
def ocr_body(en):
    imgs = '''
    <div class="cards" style="grid-template-columns:repeat(auto-fit,minmax(220px,1fr))">
      <figure class="card" style="margin:0"><img src="/assets/img/ocr-01-upload.webp" alt="A supplier invoice PDF dropped into the Odoo chat" loading="lazy" style="width:100%;border-radius:var(--r-md)"><figcaption class="small">1. The PDF arrives in the chat</figcaption></figure>
      <figure class="card" style="margin:0"><img src="/assets/img/ocr-02-extract.webp" alt="The assistant reading the invoice fields" loading="lazy" style="width:100%;border-radius:var(--r-md)"><figcaption class="small">2. Fields are read from the PDF</figcaption></figure>
      <figure class="card" style="margin:0"><img src="/assets/img/ocr-03-review.webp" alt="An invoice sent to review with the fields it could read" loading="lazy" style="width:100%;border-radius:var(--r-md)"><figcaption class="small">3. Unsure? It goes to review</figcaption></figure>
      <figure class="card" style="margin:0"><img src="/assets/img/ocr-04-posted.webp" alt="The vendor bill created as a draft in Odoo" loading="lazy" style="width:100%;border-radius:var(--r-md)"><figcaption class="small">4. The draft bill in Odoo</figcaption></figure>
    </div>'''
    if en:
      return f'''
    <p>Drop a supplier invoice PDF into a Discuss chat and mention the bot. OdooClaw reads the document, matches the supplier, checks the totals against the lines, and creates the vendor bill as a draft.</p>
    {imgs}
    <h2 id="review">When it is not sure</h2>
    <p>The honest number: in our benchmark, 15 of 31 real invoices went through end to end. The rest did not get a guessed total. They went to review carrying everything the reader did extract, and a person finished them in seconds. <b>When the OCR is not sure, the invoice goes to review. It does not invent a figure.</b></p>
    <h2 id="path">The review path</h2>
    <ul>
      <li>The chat reply says which fields are uncertain and why.</li>
      <li>The extracted values are kept, not thrown away.</li>
      <li>You correct in the normal Odoo form; nothing is posted behind your back.</li>
    </ul>
    <h2 id="why">Why it works on real paper</h2>
    <p>The reader works on the PDF's text layer first and falls back to the vision model only when there is none. Amounts are parsed with a fiscal parser, not pattern-matched, so "1.240,00" and "1,240.00" are the same number and a phone number is not an invoice total.</p>
    <div class="callout callout--neutral"><svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><circle cx="8" cy="8" r="6.5" stroke="currentColor" stroke-width="1.3"/><path d="M8 7v4M8 5h.01" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg><div>The Vision model gets {{fields}} fields correct in the benchmark. Method and date on the <a href="/benchmarks/">benchmarks page</a>.</div></div>'''
    return f'''
    <p>Suelta un PDF de una factura de proveedor en un chat de Odoo y menciona al bot. OdooClaw lee el documento, empareja al proveedor, comprueba los totales contra las líneas y crea la factura de proveedor en borrador.</p>
    {imgs}
    <h2 id="review">Cuando no está seguro</h2>
    <p>El número honesto: en nuestra prueba, 15 de 31 facturas reales pasaron de principio a fin. Las otras no recibieron un total adivinado. Fueron a revisión con todo lo que el lector sí había extraído, y una persona las terminó en segundos. <b>Cuando el OCR no está seguro, la factura va a revisión. No inventa cifras.</b></p>
    <h2 id="path">El camino de revisión</h2>
    <ul>
      <li>La respuesta en el chat dice qué campos son dudosos y por qué.</li>
      <li>Los valores extraídos se guardan, no se tiran.</li>
      <li>Corriges en el formulario normal de Odoo; no se publica nada a tus espaldas.</li>
    </ul>
    <h2 id="why">Por qué funciona con papel real</h2>
    <p>El lector usa primero la capa de texto del PDF y solo cae al modelo de visión cuando no la hay. Los importes se parsean con un parser fiscal, no con patrones, así que "1.240,00" y "1,240.00" son el mismo número y un teléfono no es el total de una factura.</p>
    <div class="callout callout--neutral"><svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><circle cx="8" cy="8" r="6.5" stroke="currentColor" stroke-width="1.3"/><path d="M8 7v4M8 5h.01" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg><div>El modelo Vision acierta {{fields}} campos en la prueba. Método y fecha en la <a href="/benchmarks/">página de rendimiento</a>.</div></div>'''

OCR = {
 "en": dict(title="Invoice OCR in Odoo: PDF to vendor bill",
            desc="How OdooClaw reads a PDF invoice, checks the totals and creates the vendor bill, with a review path when it is not sure.",
            h1="Invoice OCR: PDF to vendor bill",
            lead="The flow people actually install this for, and what happens when a scan is bad.",
            main=ocr_body(True)),
 "es": dict(title="OCR de facturas en Odoo: de PDF a factura de proveedor",
            desc="Cómo OdooClaw lee una factura en PDF, comprueba los totales y crea la factura de proveedor, con revisión cuando no está seguro.",
            h1="OCR de facturas: de PDF a factura",
            lead="El flujo por el que la gente instala esto, y qué pasa cuando el escaneo es malo.",
            main=ocr_body(False)),
}

# ------------------------------------------------------------- tier-1 short docs
SHORT = {
"/docs/upgrade/": dict(en=dict(
  title="Upgrading OdooClaw without breaking your config",
  desc="Pull the new tag, rebuild the runtime, restart the gateway. Your config and models survive; every release lists breaking changes.",
  h1="Upgrading", lead="The runtime upgrade is three commands. The module upgrade is one button. Nothing else should change.",
  main='''
    <h2 id="runtime">The runtime</h2>
    <div class="code"><div class="code__head"><span class="code__lang">bash</span><button class="copy-btn" type="button">Copy</button></div><pre><span class="p">$</span> cd /path/to/odooclaw
<span class="p">$</span> git fetch --tags && git checkout {{version}}
<span class="p">$</span> ./install.sh   # rebuilds, keeps your config and models</pre></div>
    <p>Then restart the gateway service. The installer keeps the config you edited; it adds new keys with their defaults and prints what changed.</p>
    <h2 id="module">The Odoo module</h2>
    <p>Pull the module branch for your Odoo version and update the module in Odoo. The bot user and channel settings survive the update.</p>
    <h2 id="before">Before you upgrade</h2>
    <p>Read the release entry on the <a href="/changelog/">changelog</a>. Breaking changes are listed per release, with the rollback. If a release says "none", upgrading is boring, and boring is the point.</p>
    <h2 id="rollback">Rollback</h2>
    <p>Check out the previous tag and re-run the installer. Your config and downloaded models are untouched, so the rollback is as fast as the upgrade.</p>''')),
"/docs/memory/": dict(en=dict(
  title="Memory and the knowledge base",
  desc="How OdooClaw remembers: a per-workspace memory layer and a knowledge base you can feed with your own documents.",
  h1="Memory", lead="Two layers, both on your disk, both inspectable. Nothing hidden.",
  main='''
    <h2 id="layers">The two layers</h2>
    <p><b>Conversation memory</b> keeps the thread of a chat so follow-up questions work. <b>The knowledge base</b> holds documents you add deliberately (procedures, price lists, policies) and retrieves from them when a turn needs them.</p>
    <h2 id="where">Where it lives</h2>
    <p>In the gateway workspace, on your server, as plain files and an index you can rebuild. Delete the directory and the memory is gone. There is no cloud side.</p>
    <h2 id="scope">Scope</h2>
    <p>Memory is per workspace and per database. A conversation in one database does not leak into another's answers.</p>
    <h2 id="files">What is on disk</h2>
    <p>Under <code>&lt;workspace&gt;/memory/</code> the SQLite stores hold the hot layer, the scoped historical layer and the recipes; under <code>&lt;workspace&gt;/knowledge/</code> the knowledge base keeps its markdown sources and <code>kb.sqlite</code>. Both are yours: copy them, inspect them, delete them.</p>
    <h2 id="knowledge">The knowledge base</h2>
    <p>Drop markdown files in <code>&lt;workspace&gt;/knowledge/</code> and index them, or add entries from the CLI. Retrieval injects only the few relevant tool schemas instead of all 130+.</p>
    <div class="code"><div class="code__head"><span class="code__lang">bash</span><button class="copy-btn" type="button">Copy</button></div><pre><span class="p">$</span> odooclaw knowledge add "Cierres de IVA" "..." --category workflow --tags tax
<span class="p">$</span> odooclaw knowledge index
<span class="p">$</span> odooclaw knowledge search "factura rectificativa" --limit 5
<span class="p">$</span> odooclaw knowledge list</pre></div>
    <h2 id="session">Structured session state</h2>
    <p>Beyond the transcript, a session keeps business state: the partner, company or document in play, and any confirmation waiting for the user. That is what lets a follow-up like "and the second one?" mean something. Closing a session writes a summary; with <code>skills.self_improvement.promote_on_session_close</code> it can also propose a skill.</p>
    <h2 id="engram">Strategic memory through Engram</h2>
    <p>Set <code>engram.enabled</code> and <code>engram.mcp_server</code> to connect an Engram MCP server. It adds a cross-session, cross-project memory next to the local one; the local layers keep working if it is off.</p>''')),
"/docs/proactive/": dict(en=dict(
  title="Proactive assistance, off by default",
  desc="When OdooClaw opens a conversation on its own, what it needs to be allowed to, and why it fails closed.",
  h1="Proactive assistance", lead="The assistant can speak first. It is off by default, and it fails closed.",
  main='''
    <h2 id="what">What it does</h2>
    <p>When a screen has something worth saying (a record stuck for days, a form about to lose work), the assistant can open a private chat with one concrete next step.</p>
    <h2 id="off">Off by default</h2>
    <p>Nothing messages anyone until you turn it on in the configuration, per database. The first question every cautious admin asks is "will it spam my users", and the default answers it.</p>
    <h2 id="closed">Fails closed</h2>
    <p>A user the system cannot classify never receives a proactive message. Silence, not a leak. Proactive messages go to the person whose record it is, in a private chat, never to a channel.</p>''')),
"/docs/voice/": dict(en=dict(
  title="Voice notes in and out",
  desc="Send a voice note to the OdooClaw bot and get an answer; ask for a spoken reply and it uploads audio to the chat.",
  h1="Voice", lead="Two MCP servers, both local: one listens, one speaks.",
  main='''
    <h2 id="in">Voice in</h2>
    <p>Send a voice note in Discuss and mention the bot. The <code>whisper-stt</code> server transcribes it locally and the turn continues as if you had typed it.</p>
    <h2 id="out">Voice out</h2>
    <p>Ask for a spoken answer and the <code>edge-tts</code> server renders the reply as audio and uploads it to the same chat.</p>
    <h2 id="note">A note on the servers</h2>
    <p>These are two of the six MCP servers enabled by default. If you do not use voice, they cost you nothing at rest.</p>''')),
"/docs/browser-copilot/": dict(en=dict(
  title="Browser copilot",
  desc="The OdooClaw browser extension: pair it with your gateway and get the assistant beside the Odoo tab.",
  h1="Browser copilot", lead="An optional browser extension that pairs with your gateway.",
  main='''
    <h2 id="what">What it is</h2>
    <p>A small extension that shows the assistant beside your Odoo tab and sends it the page context you approve. The assistant still runs on your gateway with your model; the extension is a window, not a brain.</p>
    <h2 id="pair">Pairing</h2>
    <p>The extension pairs with the gateway URL the installer printed, with the same token the Odoo module uses. Unpairing is deleting the stored token.</p>
    <h2 id="honest">Honest status</h2>
    <p>The copilot is the youngest piece of the project. If you deploy it for a client, pin the extension version with the gateway version.</p>''')),
"/docs/mcp/": dict(en=dict(
  title="The odooclaw_mcp module: Odoo as an MCP endpoint",
  desc="The Odoo module that exposes server actions as an MCP endpoint, and how it differs from the odooclaw-mcp package.",
  h1="MCP inside Odoo", lead="Three things carry the name MCP. This page is about the third one.",
  main='''
    <table class="table">
      <thead><tr><th>Name</th><th>What it is</th></tr></thead>
      <tbody>
        <tr><td>The gateway's MCP config</td><td>The six servers the gateway enables by default (<a href="/docs/architecture/">architecture</a>).</td></tr>
        <tr><td><code>odooclaw-mcp</code></td><td>The PyPI package with the 134 Odoo tools, for any MCP client (<a href="/mcp/">the product page</a>).</td></tr>
        <tr><td><code>odooclaw_mcp</code></td><td>This: an Odoo module that exposes Odoo server actions as an MCP endpoint.</td></tr>
      </tbody>
    </table>
    <h2 id="use">When you want this one</h2>
    <p>When an MCP client should talk to Odoo directly, without the gateway: the endpoint lives inside your Odoo, inherits its permissions, and exposes exactly the server actions you mark as exposed. Read-only actions are the default; anything that writes is opt-in per action.</p>
    <h2 id="licence">Licence</h2>
    <p>The module is LGPL-3. See the <a href="/licence/">licence page</a> for the full picture across components.</p>''')),
"/docs/security/disclosure/": dict(en=dict(
  title="Security disclosure",
  desc="How to report a security issue in OdooClaw privately, and what to expect back.",
  h1="Reporting a security issue", lead="Please do not open a public issue for a vulnerability.",
  main='''
    <h2 id="how">How to report</h2>
    <p>Email <a href="mailto:hola@nicolasramos.es">hola@nicolasramos.es</a> with the word "security" in the subject. Include the version (the gateway prints it, the module manifest holds it) and what an attacker would need already in place to exploit it.</p>
    <h2 id="expect">What to expect</h2>
    <p>An acknowledgement within two working days, a fix or a written position as fast as the work allows, and your name in the release notes if you want it. Machine readable contact: <a href="/.well-known/security.txt">security.txt</a>.</p>
    <h2 id="scope">In scope</h2>
    <p>The gateway, the three Odoo modules, and the MCP servers shipped enabled by default. Third-party MCP servers you add yourself are theirs to answer for.</p>''')),
}

# ------------------------------------------------------------------- about etc
ABOUT = dict(
title="About OdooClaw and its maintainer",
desc="Who builds OdooClaw, why a local assistant for Odoo exists, and how to reach the maintainer.",
body=f'''
<section class="section" style="padding-top:40px">
  <div class="container container--narrow">
    <h1>Who builds OdooClaw</h1>
    <p class="lead" {S}>OdooClaw is maintained by <b>Nicolás Ramos</b>, an Odoo architect based in Tenerife, Canary Islands.</p>
    <h2>Why it exists</h2>
    <p>Plenty of teams cannot send their ERP to a cloud vendor: public sector, clinics, law firms, cooperatives, or simply people who like owning their systems. Odoo already has world-class permissions and record rules; the assistant was built to inherit them, not to route around them. The result is an assistant that runs on the hardware you already bought, answers as the person who asked, and publishes every line of itself.</p>
    <h2>What the project is not</h2>
    <p>It is not a company with a sales team. It is open source with a maintainer, a paid deployment service for people who want it installed properly, and a public record: every release, every issue, every number on this site comes from a measurement or a repository.</p>
    <h2>Reach him</h2>
    <ul>
      <li>Email: <a href="mailto:hola@nicolasramos.es">hola@nicolasramos.es</a></li>
      <li>Code: <a href="https://github.com/nicolasramos/odooclaw" data-outbound>GitHub</a></li>
      <li>Models: <a href="https://huggingface.co/nicolasramos" data-outbound>Hugging Face</a></li>
      <li>Work: <a href="/services/">deployments and support</a></li>
    </ul>
  </div>
</section>''',
)

def support_body(en):
    if en:
      return f'''
<section class="section" style="padding-top:40px">
  <div class="container container--narrow">
    <h1>Where to get help</h1>
    <div class="cards" {S} style="grid-template-columns:repeat(auto-fit,minmax(260px,1fr))">
      <div class="card"><div class="card__body">
        <h3 class="card__title">Free: GitHub issues</h3>
        <p>Bugs and feature requests live at <a href="https://github.com/nicolasramos/odooclaw/issues" data-outbound>nicolasramos/odooclaw</a>. One failing turn, one log excerpt, your Odoo version: an issue like that gets answered.</p>
        <p class="small">Response is honest, not guaranteed: weekday rhythm, slower in August, faster when a client is paying for the same fix.</p>
      </div></div>
      <div class="card"><div class="card__body">
        <h3 class="card__title">Free: docs</h3>
        <p>The <a href="/docs/troubleshooting/">troubleshooting page</a> covers the four failures that account for most reports. If your case is not there, that is itself useful information for the issue you file.</p>
      </div></div>
      <div class="card"><div class="card__body">
        <h3 class="card__title">Paid: deployment and support</h3>
        <p><a href="/services/">We install it on your server</a>, connect your database, train your team, and one month of support comes with the handover.</p>
      </div></div>
    </div>
    <h2 {S}>Security issues</h2>
    <p>Never a public issue. Use the <a href="/docs/security/disclosure/">disclosure address</a>.</p>
  </div>
</section>'''
    return f'''
<section class="section" style="padding-top:40px">
  <div class="container container--narrow">
    <h1>Dónde pedir ayuda</h1>
    <div class="cards" {S} style="grid-template-columns:repeat(auto-fit,minmax(260px,1fr))">
      <div class="card"><div class="card__body">
        <h3 class="card__title">Gratis: issues de GitHub</h3>
        <p>Fallos y peticiones viven en <a href="https://github.com/nicolasramos/odooclaw/issues" data-outbound>nicolasramos/odooclaw</a>. Un turno que falla, un trozo de log y tu versión de Odoo: un issue así recibe respuesta.</p>
        <p class="small">La respuesta es honesta, no garantizada: ritmo de laborable, más lento en agosto, más rápido cuando un cliente paga por la misma corrección.</p>
      </div></div>
      <div class="card"><div class="card__body">
        <h3 class="card__title">Gratis: documentación</h3>
        <p>La <a href="/es/docs/troubleshooting/">página de problemas</a> cubre los cuatro fallos que explican la mayoría de los avisos. Si tu caso no está, eso ya es información útil para el issue que abras.</p>
      </div></div>
      <div class="card"><div class="card__body">
        <h3 class="card__title">De pago: implantación y soporte</h3>
        <p><a href="/es/services/">Lo instalamos en tu servidor</a>, conectamos tu base de datos, formamos a tu equipo y un mes de soporte va con la entrega.</p>
      </div></div>
    </div>
    <h2 {S}>Fallos de seguridad</h2>
    <p>Nunca en un issue público. Usa la dirección de <a href="/docs/security/disclosure/">divulgación</a>.</p>
  </div>
</section>'''

SUPPORT = {
 "en": dict(title="OdooClaw support and issue reporting",
            desc="Where to get free help, how to report a bug that can be fixed, and what a paid engagement includes.",
            body=support_body(True)),
 "es": dict(title="Soporte de OdooClaw",
            desc="Dónde obtener ayuda gratuita, cómo reportar un fallo y qué incluye un servicio de pago.",
            body=support_body(False)),
}

# --------------------------------------------------------------------- legal
def legal_body(en, which):
    if which == "privacy":
        h1, lead = ("Privacy policy", "Short, because there is little to say.") if en else ("Política de privacidad", "Corta, porque hay poco que contar.")
        main = ('''
    <h2>What the site does with data</h2>
    <ul>
      <li>The site is static files. It sets no first-party cookies and runs no third-party analytics.</li>
      <li>The enquiry form on the services page sends what you type to the maintainer by email, and nowhere else. Until the form endpoint is live, it opens your own email client with the text prefilled.</li>
      <li>Server logs (IP, user agent, path) exist at the hosting provider's default retention and are not used for profiling.</li>
    </ul>
    <h2>The software</h2>
    <p>OdooClaw itself sends nothing anywhere when you run a local model. If you point it at a cloud model provider, your prompts go to that provider under their terms. See the <a href="/docs/security/">security page</a>.</p>
    <h2>Who to write to</h2>
    <p><a href="mailto:hola@nicolasramos.es">hola@nicolasramos.es</a>, and ask for deletion if we ever hold something of yours.</p>'''
        if en else '''
    <h2>Qué hace el sitio con los datos</h2>
    <ul>
      <li>El sitio son ficheros estáticos. No pone cookies propias ni usa analítica de terceros.</li>
      <li>El formulario de la página de servicios manda lo que escribes al mantenedor por correo, y a ningún otro sitio. Mientras el endpoint del formulario no esté activo, abre tu propio cliente de correo con el texto rellenado.</li>
      <li>Los registros del servidor (IP, user agent, ruta) existen con la retención por defecto del hosting y no se usan para perfiles.</li>
    </ul>
    <h2>El software</h2>
    <p>OdooClaw en sí no manda nada a ningún sitio si usas un modelo local. Si apuntas a un proveedor de nube, tus mensajes van a ese proveedor con sus condiciones. Mira la <a href="/es/docs/security/">página de seguridad</a>.</p>
    <h2>A quién escribir</h2>
    <p><a href="mailto:hola@nicolasramos.es">hola@nicolasramos.es</a>, y pide el borrado si alguna vez guardamos algo tuyo.</p>''')
    else:
        h1, lead = ("Terms of use", "Plain terms, because the software is free.") if en else ("Términos de uso", "Términos simples, porque el software es libre.")
        main = ('''
    <h2>The software</h2>
    <p>OdooClaw is open source under the licences listed on the <a href="/licence/">licence page</a>: MIT for the runtime and the MCP server package, AGPL-3 and LGPL-3 for the Odoo modules. Those licences, not this page, govern the software.</p>
    <h2>This site</h2>
    <p>Provided as is, with no warranty. The numbers published here are measurements with a method and a date; hardware varies. Nothing on this site is legal or accounting advice.</p>
    <h2>The name</h2>
    <p>Odoo is a trademark of Odoo S.A. This project is independent and not endorsed by or affiliated with Odoo S.A.</p>'''
        if en else '''
    <h2>El software</h2>
    <p>OdooClaw es código abierto con las licencias de la <a href="/licence/">página de licencias</a>: MIT para el entorno y el paquete del servidor MCP, AGPL-3 y LGPL-3 para los módulos de Odoo. Esas licencias, no esta página, son las que mandan sobre el software.</p>
    <h2>Este sitio</h2>
    <p>Se ofrece tal cual, sin garantía. Los números publicados aquí son medidas con método y fecha; el hardware varía. Nada de este sitio es asesoría legal ni contable.</p>
    <h2>El nombre</h2>
    <p>Odoo es una marca de Odoo S.A. Este proyecto es independiente y no está avalado ni afiliado a Odoo S.A.</p>''')
    return f'''
<section class="section" style="padding-top:40px">
  <div class="container container--narrow">
    <h1>{h1}</h1>
    <p class="lead" {S}>{lead}</p>
    {main}
  </div>
</section>'''

LEGAL = {
 "/privacy/": dict(en=dict(title="Privacy policy", desc="What data odooclaw.dev handles, what the enquiry form does, and why there is no third-party analytics.", body=legal_body(True,"privacy"))),
 "/es/privacy/": dict(es=dict(title="Política de privacidad", desc="Qué datos trata odooclaw.dev, qué ocurre con el formulario de contacto y por qué el sitio no usa analítica de terceros.", body=legal_body(False,"privacy"))),
 "/terms/": dict(en=dict(title="Terms of use", desc="Terms of use for the odooclaw.dev site and the OdooClaw software, published as open source.", body=legal_body(True,"terms"))),
 "/es/terms/": dict(es=dict(title="Términos de uso", desc="Condiciones de uso del sitio odooclaw.dev y del software OdooClaw, publicado como código abierto.", body=legal_body(False,"terms"))),
}

LICENCE = dict(
title="Licence",
desc="OdooClaw is open source in five pieces with three licences: MIT runtime and MCP server, AGPL-3 and LGPL-3 Odoo modules.",
body=f'''
<section class="section" style="padding-top:40px">
  <div class="container container--narrow">
    <h1>Licence</h1>
    <p class="lead" {S}>OdooClaw is open source in five pieces, and they do not all carry the same licence. This page ends the argument.</p>
    <table class="table" {S}>
      <thead><tr><th>Component</th><th>Licence</th><th>Where</th></tr></thead>
      <tbody>
        <tr><td>OdooClaw runtime (gateway)</td><td><b>MIT</b></td><td><a href="https://github.com/nicolasramos/odooclaw" data-outbound>nicolasramos/odooclaw</a></td></tr>
        <tr><td>odooclaw-mcp (MCP server package)</td><td><b>MIT</b></td><td><a href="https://github.com/nicolasramos/odooclaw-mcp" data-outbound>nicolasramos/odooclaw-mcp</a></td></tr>
        <tr><td>mail_bot_odooclaw (Discuss integration)</td><td><b>AGPL-3</b></td><td>odoo-addons, branch per version</td></tr>
        <tr><td>account_dynamic_rules</td><td><b>AGPL-3</b></td><td>odoo-addons</td></tr>
        <tr><td>odooclaw_mcp (MCP endpoint inside Odoo)</td><td><b>LGPL-3</b></td><td>odoo-addons</td></tr>
      </tbody>
    </table>
    <h2 {S}>What AGPL-3 means in practice</h2>
    <p>You can install and use the modules freely, including for a client. If you modify a module and offer it to others as a service over a network, you must publish your modified source. If you only run it inside your own company, nothing changes for you.</p>
    <h2>The models</h2>
    <p>The model weights are published on Hugging Face. Check each model card for its own terms before commercial use.</p>
  </div>
</section>''',
)

NOTFOUND = {
 "en": dict(title="Page not found", desc="The page you asked for does not exist on odooclaw.dev.", noindex=True,
            body=f'''
<section class="section" style="padding-top:64px">
  <div class="container container--narrow">
    <h1>That page does not exist</h1>
    <p class="lead" {S}>The link may be old, or the page may have moved.</p>
    <div id="docs-search" data-locale="en" data-index="[]" {S}>
      <label class="small" for="nf-q">Search the docs</label>
      <input class="input" id="nf-q" type="search" placeholder="install, ocr, security…" autocomplete="off">
      <div data-search-results hidden style="border:1px solid var(--ink-200);border-radius:var(--r-md);margin-top:var(--s-2);background:var(--paper)"></div>
    </div>
    <p {S}><a class="btn btn--primary" href="/">Go to the home page</a> <a class="btn btn--ghost" href="/docs/install/" style="margin-left:var(--s-3)">Install OdooClaw</a></p>
  </div>
</section>'''),
 "es": dict(title="Página no encontrada", desc="La página que pediste no existe en odooclaw.dev.", noindex=True,
            body=f'''
<section class="section" style="padding-top:64px">
  <div class="container container--narrow">
    <h1>Esa página no existe</h1>
    <p class="lead" {S}>Puede que el enlace sea antiguo o que la página se haya movido.</p>
    <div id="docs-search" data-locale="es" data-index="[]" {S}>
      <label class="small" for="nf-q">Buscar en la documentación</label>
      <input class="input" id="nf-q" type="search" placeholder="instalar, ocr, seguridad…" autocomplete="off">
      <div data-search-results hidden style="border:1px solid var(--ink-200);border-radius:var(--r-md);margin-top:var(--s-2);background:var(--paper)"></div>
    </div>
    <p {S}><a class="btn btn--primary" href="/es/">Ir a la página principal</a> <a class="btn btn--ghost" href="/es/docs/install/" style="margin-left:var(--s-3)">Instalar OdooClaw</a></p>
  </div>
</section>'''),
}

# --------------------------------------------------------------- tier-1 pages
LADDER = [("VPS, 1 vCPU", 20), ("Intel N100", 72), ("Mac Mini M1", 146), ("Strix Halo", 221), ("RTX 5070 Ti", 620), ("M1 Ultra 64 GB", 643)]

LADDER_ROWS = "".join(
    '      <div class="ladder__row"><span class="ladder__label">%s</span><div class="ladder__track"><div class="ladder__bar" style="width:%d%%"></div></div><span class="ladder__value num">%d</span></div>\n' % (n, round(v / 643 * 100), v)
    for n, v in LADDER)

BENCH = dict(
title="OdooClaw benchmark results by hardware",
desc="Tokens per second on a 1 vCPU VPS, N100, Mac Mini M1, Strix Halo, RTX 5070 Ti and M1 Ultra, with method and date.",
body=f'''
<section class="section" style="padding-top:40px">
  <div class="container">
    <p class="breadcrumb"><a href="/">Home</a> <span>/</span> Benchmarks</p>
    <h1 style="margin-top:var(--s-4)">Benchmarks</h1>
    <p class="lead" {S}>The same model, OdooClaw Light 1.2B, measured on real hardware. Method: sustained generation on a chat prompt, tokens per second at steady state, measured November 2026.</p>
    <div class="ladder" {S}>
{LADDER_ROWS}    </div>
    <p class="small" {S}>Tokens per second, higher is better. What the number means for you: at 20 tok/s a typical answer appears in a few seconds on a 1 vCPU VPS; at 72 tok/s an N100 feels instant for chat.</p>
    <h2 {S}>Also measured</h2>
    <ul>
      <li><b>Speculative decoding:</b> +49% tokens per second on Linux.</li>
      <li><b>Model footprint:</b> under 1 GB, which is why a VPS is enough.</li>
      <li><b>Light 1.2B quality:</b> 95% accuracy on real conversations, 600/600 record creations with full schemas, and 42.4% business / 41.1% invoices on the v18 1000-case batteries. Use the 1.2B for chat on a small VPS; for bills use Medium 2.6B (94.2% conversation, 99.5% creation) or Vision (794/800 fields correct).</li>
      <li><b>Vision quality:</b> 794/800 fields correct on the invoice benchmark.</li>
    </ul>
    <div class="callout callout--neutral" {S}><svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><circle cx="8" cy="8" r="6.5" stroke="currentColor" stroke-width="1.3"/><path d="M8 7v4M8 5h.01" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg><div>Throughput is not accuracy. These numbers say how fast answers arrive on each machine; the quality numbers above say what the model gets right. Both are ours, both have a method, neither is a lab record.</div></div>
    <p {S}><a class="link-arrow" href="/models/">The models behind the numbers</a></p>
  </div>
</section>''',
)

MODELS = dict(
title="OdooClaw Light and Vision models",
desc="Two small models trained on Odoo business conversations, in GGUF and MLX, free on Hugging Face.",
body=f'''
<section class="section" style="padding-top:40px">
  <div class="container">
    <p class="breadcrumb"><a href="/">Home</a> <span>/</span> Models</p>
    <h1 style="margin-top:var(--s-4)">Our models, or yours</h1>
    <p class="lead" {S}>Two small models trained on Odoo business conversations, plus the door open to any model you already run.</p>
    <div class="cards" {S} style="grid-template-columns:repeat(auto-fit,minmax(300px,1fr))">
      <div class="model-card">
        <div class="model-card__head"><h3 class="model-card__name">OdooClaw Light 1.2B</h3><span class="model-card__tag">chat + tools</span></div>
        <p class="small">Fine tuned on {{training_examples}} real business examples. 95% accuracy on real conversations, 600/600 record creations with full schemas. GGUF and MLX.</p>
        <div class="model-card__stats">
          <div class="model-card__stat"><b class="num">95%</b><span>real conversations</span></div>
          <div class="model-card__stat"><b class="num">600/600</b><span>record creations</span></div>
        </div>
      </div>
      <div class="model-card">
        <div class="model-card__head"><h3 class="model-card__name">OdooClaw Vision</h3><span class="model-card__tag">documents</span></div>
        <p class="small">Invoice and document extraction straight from the PDF: 794/800 fields correct in the benchmark. Reads the text layer first, vision only when there is none.</p>
        <div class="model-card__stats">
          <div class="model-card__stat"><b class="num">794/800</b><span>fields correct</span></div>
          <div class="model-card__stat"><b class="num">15/31</b><span>real invoices end to end</span></div>
        </div>
      </div>
    </div>
    <p class="small" {S}>Trained on {{training_examples}} business conversations. Results measured on our benchmark, method on the <a href="/benchmarks/">benchmarks page</a>. Check each model card on Hugging Face for its own terms before commercial use.</p>
    <h2 {S}>Bring your own model</h2>
    <p>The gateway speaks the OpenAI-compatible API, so any model server you already run works: llama.cpp, vLLM, Ollama, oMLX, or a cloud endpoint if you choose one. Keep the Vision endpoint for document work or turn document reading off.</p>
    <p {S}><a class="btn btn--primary" href="https://huggingface.co/nicolasramos" data-outbound>Browse the models on Hugging Face</a></p>
  </div>
</section>''',
)

COMPARE = dict(
title="Local vs cloud AI for Odoo: an honest comparison",
desc="Where your data lives, who the assistant acts as, what it can write and what happens offline, compared by category.",
body=f'''
<section class="section" style="padding-top:40px">
  <div class="container">
    <p class="breadcrumb"><a href="/">Home</a> <span>/</span> Compare</p>
    <h1 style="margin-top:var(--s-4)">Local assistant or cloud AI for Odoo</h1>
    <p class="lead" {S}>Compared by category, not by brand. No vendor claims about anyone else's product, only the structural differences.</p>
    <table class="table" {S}>
      <thead><tr><th></th><th>Cloud AI assistant</th><th>Generic chatbot on Odoo</th><th>OdooClaw</th></tr></thead>
      <tbody>
        <tr><td><b>Where data lives</b></td><td>Prompts leave your server, under the vendor's terms</td><td>Depends on the integration</td><td>On your server, with a local model</td></tr>
        <tr><td><b>Who it acts as</b></td><td>Usually a service account</td><td>Often a superuser</td><td>The asking user, with their record rules</td></tr>
        <tr><td><b>What it can write</b></td><td>Whatever the connector allows</td><td>Whatever the code allows</td><td>What the user can, gated by ToolGuard</td></tr>
        <tr><td><b>Monthly cost</b></td><td>Per-seat or per-token subscription</td><td>License plus hosting</td><td>The server you already run</td></tr>
        <tr><td><b>Offline</b></td><td>Down</td><td>Depends</td><td>Keeps working</td></tr>
        <tr><td><b>Who can audit it</b></td><td>The vendor</td><td>The vendor</td><td>You, it is on your disk</td></tr>
      </tbody>
    </table>
    <h2 {S}>When cloud is the right choice</h2>
    <p>Honestly: if you have no server and nobody to run one, a cloud assistant is the pragmatic answer, and a managed Odoo with its native AI features may be exactly right for you. OdooClaw is for teams who already own the hardware, or whose data cannot leave.</p>
    <h2 {S}>When generic chatbots fall short</h2>
    <p>A chatbot wired to Odoo as a superuser is a demo until someone audits what it can touch. If it cannot answer "who is this acting as", it is not ready for an accountant.</p>
    <p {S}><a class="btn btn--primary" href="/docs/install/">Install OdooClaw</a> <a class="btn btn--ghost" href="/docs/security/">Read the security model</a></p>
  </div>
</section>''',
)

CONTRIB = dict(
title="Contributing to OdooClaw",
desc="How to contribute: issues, branches per Odoo version, and the pull request flow across the runtime and the modules.",
body=f'''
<section class="section" style="padding-top:40px">
  <div class="container container--narrow">
    <h1>Contributing</h1>
    <p class="lead" {S}>Small and boring, on purpose.</p>
    <ul>
      <li><b>Issues</b> at <a href="https://github.com/nicolasramos/odooclaw/issues" data-outbound>nicolasramos/odooclaw</a>: one failing turn, one log excerpt, your Odoo version.</li>
      <li><b>The runtime</b> is one repository, one main branch. <a href="https://github.com/nicolasramos/odooclaw/blob/main/CONTRIBUTING.md" data-outbound>CONTRIBUTING.md</a> holds the details.</li>
      <li><b>The Odoo modules</b> keep one branch per Odoo version (16.0, 17.0, 18.0, 19.0). Fix forward on the newest branch that applies.</li>
      <li><b>The MCP tools</b> live in <a href="https://github.com/nicolasramos/odooclaw-mcp" data-outbound>odooclaw-mcp</a>. New tools ship with their schema and a test.</li>
    </ul>
    <p {S}>See the <a href="/roadmap/">roadmap</a> for what is already in motion.</p>
  </div>
</section>''',
)

ROADMAP = dict(
title="OdooClaw roadmap",
desc="What is next for OdooClaw, stated honestly: current work, next candidates, and what is deliberately not planned.",
body=f'''
<section class="section" style="padding-top:40px">
  <div class="container container--narrow">
    <h1>Roadmap</h1>
    <p class="lead" {S}>Stated honestly: what is in motion, what is next, and what is not planned.</p>
    <h2>In motion</h2>
    <ul>
      <li>Widening the invoice benchmark beyond the current 31 real invoices, and publishing the failures as well as the passes.</li>
      <li>Odoo 19 module work: <code>odooclaw_evolution</code> ships for 16.0, 17.0, 18.0 and 19.0, with 38 tests per version.</li>
      <li>Tool catalogue descriptions: the registry ships names today, descriptions are being written per domain.</li>
    </ul>
    <h2>Next candidates</h2>
    <ul>
      <li>Report generation turns (the reads landed in v1.2.2; the writing side is open).</li>
      <li>Multi-agent setups beyond the single assistant.</li>
    </ul>
    <h2>Not planned</h2>
    <ul>
      <li>A hosted cloud version. The point is your hardware.</li>
      <li>Per-seat licensing. The runtime stays MIT.</li>
    </ul>
    <p {S}>Priorities move with client work; the <a href="https://github.com/nicolasramos/odooclaw/issues" data-outbound>issue tracker</a> is the live truth.</p>
  </div>
</section>''',
)


# ------------------------------------------------------------- the Tower
def tower_body(en):
    if en:
        return """
    <p><code>odooclaw_tower</code> is an optional Odoo module. Install it and <b>Discuss &rarr; La Torre</b> opens a 3D cutaway of an office building that mirrors the Odoo database it runs on: five floors by functional domain, one room per app or state, and a real number on every room.</p>
    <figure class="card" style="margin:0"><img src="/assets/img/tower.webp" alt="The OdooClaw Tower inside Odoo: five floors of rooms with live counters and the agent chat on the right" loading="lazy" style="width:100%;border-radius:var(--r-md)"><figcaption class="small">Discuss &rarr; La Torre, inside Odoo 18</figcaption></figure>
    <h2 id="what">What the building shows</h2>
    <ul>
      <li><b>Floors are domains</b>: ground floor for reception and service (web, calendar, knowledge, helpdesk), then sales, purchases and stock, finance, and operations and people.</li>
      <li><b>Rooms are apps or queues</b>: an installed module or a concrete state of one (draft quotations, confirmed orders, posted invoices still unpaid, pending receipts, overdue tasks) with its count read from your database when the page loads.</li>
      <li><b>An app that is not installed is a room under construction</b>: no counters, no people.</li>
      <li><b>People sit where there is work</b>: a room with pending items has one or two people, an empty queue has none. The agent is the coral figure with the OC badge, in the room it is working in.</li>
    </ul>
    <h2 id="how">Where the numbers come from</h2>
    <p>Nothing is a fixture. The state is computed server side from <code>ir.module.module</code> (which apps are installed) and <code>search_count</code> over real records (<code>sale.order</code>, <code>purchase.order</code>, <code>stock.picking</code>, <code>account.move</code>, <code>project.task</code>, <code>hr.expense</code>, and the counters of the areas defined in <code>mail.odooclaw.area</code>). No demo data ships in the module: the building you see is your database.</p>
    <h2 id="chat">Talk to the agent from the tower</h2>
    <p>When the module runs inside Odoo with the gateway connected, the chat on the right is the real assistant: the message goes to the bot DM and the answer comes back without leaving the page. Outside Odoo, in the standalone prototype, the agent script and the chat are simulated.</p>
    <h2 id="install">Install</h2>
    <p>The module lives in <a href="https://github.com/nicolasramos/odoo-addons" data-outbound>nicolasramos/odoo-addons</a> on every version branch (16.0, 17.0, 18.0, 19.0 and 20.0) and travels with the same release as the rest of the product, from <code>v1.2.5</code> on:</p>
    <pre><code>odoo -d &lt;your-db&gt; -i odooclaw_tower</code></pre>
    <p>It installs next to <code>mail_bot_odooclaw</code>; the <b>Torre</b> button in the top bar opens the same tower in a dialog from any screen. Keys: <b>1</b>-<b>5</b> floor view, <b>N</b> day or night, <b>C</b> follow the agent, <b>Space</b> pause, <b>Esc</b> back to the tower.</p>
    <p class="small">Spanish and English interface. See <a href="/docs/install/">Install</a> for the runtime and <a href="/docs/channels/">Channels</a> for the gateway.</p>"""
    return """
    <p><code>odooclaw_tower</code> es un módulo opcional de Odoo. Lo instalas y <b>Discuss &rarr; La Torre</b> abre un corte en 3D de un edificio de oficinas que refleja la base de datos de Odoo donde corre: cinco plantas por dominio funcional, una sala por app o estado, y un número real en cada sala.</p>
    <figure class="card" style="margin:0"><img src="/assets/img/tower.webp" alt="La Torre de OdooClaw dentro de Odoo: cinco plantas de salas con contadores en vivo y el chat del agente a la derecha" loading="lazy" style="width:100%;border-radius:var(--r-md)"><figcaption class="small">Discuss &rarr; La Torre, dentro de Odoo 18</figcaption></figure>
    <h2 id="what">Qué enseña el edificio</h2>
    <ul>
      <li><b>Las plantas son dominios</b>: planta baja de recepción y servicio (web, calendario, conocimiento, soporte), después comercial, compras y almacén, finanzas, y operaciones y personas.</li>
      <li><b>Las salas son apps o colas</b>: un módulo instalado o un estado concreto suyo (presupuestos en borrador, pedidos confirmados, facturas publicadas sin cobrar, recepciones pendientes, tareas atrasadas) con el recuento leído de tu base de datos al cargar la página.</li>
      <li><b>Una app sin instalar es una sala en obras</b>: sin contadores y sin personas.</li>
      <li><b>La gente se sienta donde hay trabajo</b>: una sala con pendientes tiene una o dos personas, una cola vacía no tiene ninguna. El agente es la figura coral con la chapa OC, en la sala en la que está trabajando.</li>
    </ul>
    <h2 id="how">De dónde salen los números</h2>
    <p>Nada es de mentira. El estado se calcula en el servidor desde <code>ir.module.module</code> (qué apps están instaladas) y <code>search_count</code> sobre registros reales (<code>sale.order</code>, <code>purchase.order</code>, <code>stock.picking</code>, <code>account.move</code>, <code>project.task</code>, <code>hr.expense</code>, y los contadores de las áreas definidas en <code>mail.odooclaw.area</code>). El módulo no lleva datos de demostración: el edificio que ves es tu base de datos.</p>
    <h2 id="chat">Hablar con el agente desde la torre</h2>
    <p>Cuando el módulo corre dentro de Odoo con el gateway conectado, el chat de la derecha es el asistente de verdad: el mensaje va al DM del bot y la respuesta vuelve sin salir de la página. Fuera de Odoo, en el prototipo suelto, el guion del agente y el chat son simulados.</p>
    <h2 id="install">Instalar</h2>
    <p>El módulo vive en <a href="https://github.com/nicolasramos/odoo-addons" data-outbound>nicolasramos/odoo-addons</a> en todas las ramas de versión (16.0, 17.0, 18.0, 19.0 y 20.0) y viaja con la misma release que el resto del producto, desde <code>v1.2.5</code>:</p>
    <pre><code>odoo -d &lt;tu-bd&gt; -i odooclaw_tower</code></pre>
    <p>Se instala junto a <code>mail_bot_odooclaw</code>; el botón <b>Torre</b> de la barra superior abre la misma torre en un diálogo desde cualquier pantalla. Teclas: <b>1</b>-<b>5</b> vista de planta, <b>N</b> día o noche, <b>C</b> seguir al agente, <b>Espacio</b> pausa, <b>Esc</b> volver a la torre.</p>
    <p class="small">Interfaz en español e inglés. Ver <a href="/es/docs/install/">Instalación</a> para el entorno y <a href="/es/docs/channels/">Canales</a> para el gateway.</p>"""


TOWER = {
 "en": dict(title="The OdooClaw Tower: your Odoo as a 3D office",
            desc="The Tower draws your Odoo as a 3D office: a floor per domain, a room per app with live counters from your database, and the agent at work in its room.",
            h1="The Tower: your Odoo, floor by floor",
            lead="An optional Odoo module that turns the install into a 3D office building with real counters, and keeps the chat inside Odoo.",
            main=tower_body(True),
            toc=[("what", "What the building shows"), ("how", "Where the numbers come from"), ("chat", "Talk to the agent"), ("install", "Install")]),
 "es": dict(title="La Torre de OdooClaw: tu Odoo como oficina en 3D",
            desc="La Torre dibuja tu Odoo como oficina en 3D: una planta por dominio, una sala por app con contadores reales de tu base de datos y el agente en su sala.",
            h1="La Torre: tu Odoo, planta a planta",
            lead="Un módulo opcional de Odoo que convierte la instalación en un edificio de oficinas en 3D con contadores reales, y deja el chat dentro de Odoo.",
            main=tower_body(False),
            toc=[("what", "Qué enseña el edificio"), ("how", "De dónde salen los números"), ("chat", "Hablar con el agente"), ("install", "Instalar")]),
}


# ------------------------------------------------------------- inside Odoo (artifacts, sessions, scheduled tasks)
def inside_body(en):
    if en:
        return """
    <p>Besides the chat and the Tower, the Odoo module adds three sections to <b>Discuss</b> that mirror what the assistant has done: <a href="#artifacts">Artifacts</a>, <a href="#sessions">Sessions</a> and <a href="#scheduled">Scheduled Tasks</a>. They live inside the Odoo web client: no separate tab, no external dashboard.</p>
    <h2 id="artifacts">Artifacts</h2>
    <p>Discuss &rarr; <b>Artifacts</b> lists what the assistant produced in a conversation: a document, a table, a chart, a snippet of code, or the proof of a change it applied. Each artifact has a type (<code>document</code>, <code>table</code>, <code>code</code>, <code>chart</code>, <code>other</code>), a role in the flow (<code>document</code>, proposed change, check, apply proof) and a state: <b>proposed</b>, <b>applied</b>, <b>rejected</b> or <b>expired</b>.</p>
    <ul>
      <li>The content is stored as sanitized HTML, searchable as plain text; tags, the conversation and the engine session it came from are kept as references.</li>
      <li>Only its owner and administrators see an artifact; it never crosses companies.</li>
      <li>A proposal is accepted or rejected from the artifact itself; rejected and expired ones can be archived without deleting them.</li>
    </ul>
    <h2 id="sessions">Sessions</h2>
    <p>Discuss &rarr; <b>Sessions</b> is a read-only mirror of the gateway session registry. Opening the menu synchronizes it (new sessions appear, changed ones update, sessions the gateway no longer lists are removed); the <b>Synchronize</b> button does the same on demand.</p>
    <ul>
      <li>The list shows subject, owner, channel, active document, state, last message and last update; each session opens a form with its transcript, the skills it proposed, the changes it applied and the artifacts it produced, each linking to its record in Odoo.</li>
      <li>There is no New button: the gateway is the source of truth, so sessions cannot be created, edited or deleted in Odoo.</li>
      <li>A regular user only sees their own sessions; an administrator sees the sessions of the companies they share.</li>
      <li>Search covers subject, document and last message, with one filter per channel and state value the mirrored rows carry, plus a <b>My sessions</b> shortcut.</li>
    </ul>
    <h2 id="scheduled">Scheduled Tasks</h2>
    <p>Discuss &rarr; <b>Scheduled Tasks</b> lists the cron jobs the assistant owns on the gateway: reminders and recurring tasks anyone can create from the chat ("remind me tomorrow at 19:00 to call Pepe").</p>
    <ul>
      <li>Each row carries the name, the message it will post, whether it is enabled, the schedule (a one-off date, a fixed interval or a cron expression with its timezone), the next and last run, and the last status.</li>
      <li>The list synchronizes when the menu opens, when the list is read, and with the <b>Synchronize</b> button; <b>Pause</b> and <b>Resume</b> act on the gateway, not only on the mirror.</li>
      <li>It shows your tasks; administrators see the ones of their companies.</li>
    </ul>
    <h2 id="tower">And the Tower</h2>
    <p>The same module ships the 3D office building: <a href="/docs/tower/">see the Tower page</a>.</p>
    <p class="small">All three sections ship in <code>mail_bot_odooclaw</code> on every version branch (16.0, 17.0, 18.0, 19.0 and 20.0), with Spanish and English translations.</p>"""
    return """
    <p>Además del chat y de La Torre, el módulo de Odoo añade tres secciones a <b>Discuss</b> que reflejan lo que ha hecho el asistente: <a href="#artifacts">Artefactos</a>, <a href="#sessions">Sesiones</a> y <a href="#scheduled">Tareas programadas</a>. Viven dentro del cliente web de Odoo: sin pestaña aparte ni panel externo.</p>
    <h2 id="artifacts">Artefactos</h2>
    <p>Discuss &rarr; <b>Artifacts</b> lista lo que el asistente ha producido en una conversación: un documento, una tabla, un gráfico, un trozo de código o la prueba de un cambio aplicado. Cada artefacto tiene un tipo (<code>document</code>, <code>table</code>, <code>code</code>, <code>chart</code>, <code>other</code>), un papel en el flujo (<code>document</code>, cambio propuesto, comprobación, prueba de aplicación) y un estado: <b>propuesto</b>, <b>aplicado</b>, <b>rechazado</b> o <b>caducado</b>.</p>
    <ul>
      <li>El contenido se guarda como HTML saneado, buscable como texto plano; las etiquetas, la conversación y la sesión del motor de la que viene se guardan como referencias.</li>
      <li>Solo su dueño y los administradores ven un artefacto; nunca cruza compañías.</li>
      <li>Una propuesta se acepta o se rechaza desde el propio artefacto; los rechazados y caducados se pueden archivar sin borrarlos.</li>
    </ul>
    <h2 id="sessions">Sesiones</h2>
    <p>Discuss &rarr; <b>Sessions</b> es un espejo de solo lectura del registro de sesiones del gateway. Al abrir el menú se sincroniza (aparecen las nuevas, se actualizan las cambiadas y se quitan las que el gateway ya no lista); el botón <b>Synchronize</b> hace lo mismo a mano.</p>
    <ul>
      <li>La lista muestra asunto, dueño, canal, documento activo, estado, último mensaje y última actualización; cada sesión abre un formulario con su transcripción, las skills que propuso, los cambios que aplicó y los artefactos que produjo, cada uno enlazado a su registro en Odoo.</li>
      <li>No hay botón de nuevo: el gateway es la fuente de verdad, así que las sesiones no se crean, editan ni borran en Odoo.</li>
      <li>Un usuario normal solo ve sus sesiones; un administrador ve las de las compañías que comparte.</li>
      <li>La búsqueda cubre asunto, documento y último mensaje, con un filtro por cada canal y estado que llevan las filas espejadas, y un atajo <b>Mis sesiones</b>.</li>
    </ul>
    <h2 id="scheduled">Tareas programadas</h2>
    <p>Discuss &rarr; <b>Scheduled Tasks</b> lista las tareas programadas del asistente en el gateway: recordatorios y tareas recurrentes que cualquiera crea desde el chat («recuérdame mañana a las 19:00 llamar a Pepe»).</p>
    <ul>
      <li>Cada fila lleva el nombre, el mensaje que publicará, si está activa, la programación (una fecha puntual, un intervalo fijo o una expresión cron con su zona horaria), la próxima y la última ejecución y el último estado.</li>
      <li>La lista se sincroniza al abrir el menú, al leer la lista y con el botón <b>Synchronize</b>; <b>Pause</b> y <b>Resume</b> actúan sobre el gateway, no solo sobre el espejo.</li>
      <li>Muestra tus tareas; los administradores ven las de sus compañías.</li>
    </ul>
    <h2 id="tower">Y La Torre</h2>
    <p>El mismo módulo trae el edificio de oficinas en 3D: <a href="/es/docs/tower/">ver la página de La Torre</a>.</p>
    <p class="small">Las tres secciones van en <code>mail_bot_odooclaw</code> en todas las ramas de versión (16.0, 17.0, 18.0, 19.0 y 20.0), con traducciones a español e inglés.</p>"""


INSIDE = {
 "en": dict(title="Artifacts, Sessions and Scheduled Tasks inside Odoo",
            desc="The Odoo module adds Artifacts, Sessions and Scheduled Tasks to Discuss: what the assistant produced, the sessions it runs and its cron jobs, all inside Odoo.",
            h1="Inside Odoo: artifacts, sessions and scheduled tasks",
            lead="Three sections of Discuss that mirror what the assistant has done and what it will do, with no separate window.",
            main=inside_body(True),
            toc=[("artifacts", "Artifacts"), ("sessions", "Sessions"), ("scheduled", "Scheduled Tasks"), ("tower", "And the Tower")]),
 "es": dict(title="Artefactos, sesiones y tareas programadas dentro de Odoo",
            desc="El módulo de Odoo añade Artefactos, Sesiones y Tareas programadas a Discuss: lo que produjo el asistente, sus sesiones y sus tareas, sin salir de Odoo.",
            h1="Dentro de Odoo: artefactos, sesiones y tareas programadas",
            lead="Tres secciones de Discuss que reflejan lo que ha hecho el asistente y lo que hará, sin ninguna ventana aparte.",
            main=inside_body(False),
            toc=[("artifacts", "Artefactos"), ("sessions", "Sesiones"), ("scheduled", "Tareas programadas"), ("tower", "Y La Torre")]),
}
