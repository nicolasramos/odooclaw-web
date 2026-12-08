#!/usr/bin/env python3
"""Página del modelo de decisión (EN + ES).

Una sola idea: el modelo que clasifica no es el que conversa. Cada área tiene
su pipeline, su modelo y su umbral de escalado, y cada decisión queda escrita.
"""

T = dict(
    en=dict(
        eyebrow="Decision model",
        title="One decision model per area",
        desc="Classify emails, tickets and leads with a small model per area, a JSON decision and a human threshold. The chat model only steps in to talk.",
        lead="The model that talks is not the model that decides. OdooClaw separates them: a small, cheap model reads each message and says what it is. The big one only comes in when somebody has to answer.",
        s1="A single model for everything is a queue",
        p1=["Running every email, every ticket and every lead through the same conversational model is expensive, slow and hard to audit. At a hundred a day it works. At a thousand it becomes a queue.",
            "Classification is a different job: short input, fixed categories, a decision, no conversation."],
        s2="How it decides",
        steps=[("Each area has its pipeline.", "Support, CRM, purchasing or inbox triage: each one has its own rules, its own instructions and its own model."),
               ("The model reads and answers with a decision.", "Not prose: an action, a stage and a body. If the answer does not fit the contract, it is not applied."),
               ("The decision is written down.", "Model, mode, decision, stage and error stay in the run record. Every classification can be reviewed later."),
               ("What is not clear goes to a person.", "A threshold decides when to stop trying and hand the case over with its context.")],
        s3="The contract",
        p3="A decision is a short JSON object. This is the shape it takes in a helpdesk pipeline:",
        code='''{
  "decision": "delivery incident",
  "stage": "To answer",
  "action": "post_chatter_message",
  "body": "Order 1042: the shipping label is missing."
}''',
        p3b="The same contract serves a lead, an invoice or a supplier email. Changing the area changes the instructions and the model, not the machinery.",
        s4="Where it is used",
        cards=[("Inbox", "Each email is classified by type and the invoices are separated from the noise."),
               ("Support", "The ticket arrives with its area, its stage and a first reply drafted."),
               ("CRM", "A lead is scored and routed with the reason written down."),
               ("Purchasing", "A supplier document is identified before anyone types it.")],
        s5="What it does not do",
        limits=["It does not train on your data by default. It classifies with the model you point it at.",
                "It does not decide money. Creating, paying or posting stays behind a person or a rule you wrote.",
                "It does not replace your Odoo rules. If the data is wrong, the decision will be wrong too.",
                "It does not guess. A decision outside the contract goes to review."],
        req="One pipeline per area, any OpenAI-compatible model, and a threshold.",
        cta="Read the architecture",
        cta2="See the use cases",
        repo="View the repository",
    ),
    es=dict(
        eyebrow="Modelo de decisión",
        title="Un modelo de decisión para cada área",
        desc="Clasifica correos, tickets y oportunidades con un modelo pequeño por área, una decisión en JSON y un umbral humano. El modelo que conversa solo entra a hablar.",
        lead="El modelo que conversa no es el que decide. OdooClaw los separa: un modelo pequeño y barato lee cada mensaje y dice qué es. El grande solo entra cuando hay que responder.",
        s1="Un solo modelo para todo es una cola",
        p1=["Pasar cada correo, cada ticket y cada oportunidad por el mismo modelo conversacional es caro, lento y difícil de auditar. Con cien al día funciona. Con mil se convierte en una cola.",
            "Clasificar es otro oficio: entrada corta, categorías fijas, una decisión, nada de conversación."],
        s2="Cómo decide",
        steps=[("Cada área tiene su pipeline.", "Soporte, CRM, compras o triaje de bandeja: cada una con sus reglas, sus instrucciones y su modelo."),
               ("El modelo lee y responde con una decisión.", "No prosa: una acción, una etapa y un cuerpo. Si la respuesta no encaja con el contrato, no se aplica."),
               ("La decisión queda escrita.", "Modelo, modo, decisión, etapa y error se guardan en el registro del run. Cada clasificación se puede revisar después."),
               ("Lo que no está claro va a una persona.", "Un umbral decide cuándo dejar de intentarlo y pasar el caso con su contexto.")],
        s3="El contrato",
        p3="Una decisión es un objeto JSON corto. Esta es la forma que toma en un pipeline de helpdesk:",
        code='''{
  "decision": "incidencia de entrega",
  "stage": "Por responder",
  "action": "post_chatter_message",
  "body": "Pedido 1042: falta la etiqueta de envío."
}''',
        p3b="El mismo contrato sirve para una oportunidad, una factura o un correo de proveedor. Cambiar de área cambia las instrucciones y el modelo, no la maquinaria.",
        s4="Dónde se usa",
        cards=[("Bandeja", "Cada correo se clasifica por tipo y las facturas se separan del ruido."),
               ("Soporte", "El ticket llega con su área, su etapa y un primer borrador de respuesta."),
               ("CRM", "La oportunidad se puntúa y se enruta con el motivo escrito."),
               ("Compras", "El documento del proveedor se identifica antes de que nadie lo teclee.")],
        s5="Qué no hace",
        limits=["No entrena con tus datos por defecto. Clasifica con el modelo que le pongas.",
                "No decide dinero. Crear, pagar o contabilizar sigue detrás de una persona o de una regla tuya.",
                "No sustituye tus reglas de Odoo. Si el dato está mal, la decisión estará mal.",
                "No adivina. Una decisión fuera del contrato va a revisión."],
        req="Un pipeline por área, un modelo compatible con OpenAI y un umbral.",
        cta="Leer la arquitectura",
        cta2="Ver los casos",
        repo="Ver el repositorio",
    ),
)


def body(locale):
    t = T[locale]
    docs = "/docs/architecture/" if locale == "en" else "/es/docs/architecture/"
    cases = "/cases/" if locale == "en" else "/es/cases/"
    steps = "".join(f"<li><b>{a.rstrip('.')}.</b> {b}</li>" for a, b in t["steps"])
    cards = "".join(f'<div class="card"><div class="card__body"><h3 class="card__title">{a}</h3><p class="small">{b}</p></div></div>'
                    for a, b in t["cards"])
    limits = "".join(f"<li>{x}</li>" for x in t["limits"])
    paras = "".join(f"<p>{x}</p>" for x in t["p1"])
    return f'''
<section class="section" style="padding-top:40px">
  <div class="container container--narrow">
    <p class="eyebrow">{t["eyebrow"]}</p>
    <h1>{t["title"]}</h1>
    <p class="lead">{t["lead"]}</p>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container container--narrow case-body">
    <h2>{t["s1"]}</h2>
    {paras}
    <h2>{t["s2"]}</h2>
    <ol class="case-steps">{steps}</ol>
    <h2>{t["s3"]}</h2>
    <p>{t["p3"]}</p>
    <pre class="decision-code"><code>{t["code"]}</code></pre>
    <p>{t["p3b"]}</p>
    <h2>{t["s4"]}</h2>
    <div class="cards">{cards}</div>
    <h2>{t["s5"]}</h2>
    <ul>{limits}</ul>
    <p class="small"><b>{"Requires" if locale == "en" else "Requisitos"}:</b> {t["req"]}</p>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container container--narrow">
    <div class="case-cta">
      <a class="btn btn--primary" href="{docs}">{t["cta"]}</a>
      <a class="btn" href="{cases}">{t["cta2"]}</a>
      <a class="btn" href="https://github.com/nicolasramos/odooclaw" rel="noopener">{t["repo"]}</a>
    </div>
  </div>
</section>'''


CSS = """
.decision-code { background: #0B0710; color: #F4F1EA; border-radius: var(--r-md); padding: var(--s-4) var(--s-5);
  overflow-x: auto; font-size: .875rem; line-height: 1.55; margin: var(--s-4) 0 var(--s-5); }
.decision-code code { font-family: var(--font-mono, ui-monospace, monospace); white-space: pre; }
"""
