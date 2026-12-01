/* OdooClaw site behaviour. No frameworks, no third party scripts.
   Analytics: self-hosted, cookie free, plugged in via ANALYTICS_ENDPOINT
   (a Plausible/Umami style /api/event). Empty until the NAS instance is
   pointed at the domain (IA section 11). */
(function () {
  "use strict";

  var ANALYTICS_ENDPOINT = ""; // e.g. "https://odooclaw.dev/api/event"
  var FORM_ENDPOINT = ""; // services enquiry, confirmed by the maintainer (IA D3)
  var SUBSCRIBE_ENDPOINT = ""; // release notes mailing list

  function track(name, data) {
    try {
      if (ANALYTICS_ENDPOINT) {
        var body = JSON.stringify({ event: name, url: location.pathname, ts: Date.now() });
        if (data) {
          for (var k in data) body = body.slice(0, -1) + ', "' + k + '": ' + JSON.stringify(data[k]) + "}";
        }
        if (navigator.sendBeacon) {
          navigator.sendBeacon(ANALYTICS_ENDPOINT, new Blob([body], { type: "application/json" }));
        } else if (fetch) {
          fetch(ANALYTICS_ENDPOINT, { method: "POST", body: body, keepalive: true });
        }
      }
    } catch (e) { /* analytics must never break the page */ }
  }

  function ready(fn) {
    if (document.readyState !== "loading") fn();
    else document.addEventListener("DOMContentLoaded", fn);
  }

  ready(function () {
    /* ---------- mobile menu ---------- */
    var menu = document.getElementById("mobile-menu");
    var openBtn = document.querySelector(".site-header .menu-btn");
    var closeBtn = menu ? menu.querySelector(".menu-btn") : null;

    function setMenu(open) {
      if (!menu) return;
      menu.hidden = !open;
      if (openBtn) openBtn.setAttribute("aria-expanded", String(open));
      document.body.style.overflow = open ? "hidden" : "";
      if (open) {
        var first = menu.querySelector("a, button");
        if (first) first.focus();
      }
    }
    if (openBtn) openBtn.addEventListener("click", function () { setMenu(menu.hidden); });
    if (closeBtn) closeBtn.addEventListener("click", function () { setMenu(false); });
    if (menu) {
      menu.addEventListener("click", function (e) {
        if (e.target.closest("a")) setMenu(false);
      });
      document.addEventListener("keydown", function (e) {
        if (e.key === "Escape" && !menu.hidden) { setMenu(false); if (openBtn) openBtn.focus(); }
      });
    }

    /* ---------- product disclosure ---------- */
    var disc = document.getElementById("disclosure-product");
    var discBtn = document.querySelector('[data-disclosure="product"]');
    if (disc && discBtn) {
      function setDisc(open) {
        disc.hidden = !open;
        discBtn.setAttribute("aria-expanded", String(open));
      }
      discBtn.addEventListener("click", function (e) {
        e.preventDefault();
        setDisc(disc.hidden);
      });
      discBtn.addEventListener("keydown", function (e) {
        if (e.key === "ArrowDown") { e.preventDefault(); setDisc(true); var a = disc.querySelector("a"); if (a) a.focus(); }
      });
      document.addEventListener("click", function (e) {
        if (!disc.hidden && !e.target.closest(".disclosure") && !e.target.closest('[data-disclosure]')) setDisc(false);
      });
      document.addEventListener("keydown", function (e) {
        if (e.key === "Escape" && !disc.hidden) { setDisc(false); discBtn.focus(); }
      });
    }

    /* ---------- copy buttons ---------- */
    document.querySelectorAll(".copy-btn").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var box = btn.closest(".code");
        var pre = box ? box.querySelector("pre") : null;
        if (!pre) return;
        var text = pre.textContent.replace(/^\$\s?/, "").trim();
        function done() {
          var label = btn.querySelector("span") || btn;
          var old = label.textContent;
          label.textContent = label.textContent.indexOf("Copy") === -1 ? "Copiado" : "Copied";
          btn.setAttribute("data-copied", "1");
          setTimeout(function () { label.textContent = old; btn.removeAttribute("data-copied"); }, 1600);
        }
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(text).then(function () { track("install_copy"); done(); }, function () { fallback(); });
        } else { fallback(); }
        function fallback() {
          var ta = document.createElement("textarea");
          ta.value = text;
          ta.style.position = "fixed"; ta.style.opacity = "0";
          document.body.appendChild(ta); ta.select();
          try { document.execCommand("copy"); } catch (e) {}
          document.body.removeChild(ta);
          track("install_copy"); done();
        }
      });
    });

    /* ---------- install platform tabs ---------- */
    var tablist = document.querySelector('.tabs[role="tablist"]');
    if (tablist) {
      var tabs = Array.prototype.slice.call(tablist.querySelectorAll('[role="tab"]'));
      var panels = Array.prototype.slice.call(tablist.querySelectorAll(".tabpanel"));
      function select(i) {
        tabs.forEach(function (t, j) {
          t.setAttribute("aria-selected", String(i === j));
          t.tabIndex = i === j ? 0 : -1;
        });
        panels.forEach(function (p, j) { p.hidden = i !== j; });
      }
      tabs.forEach(function (t, i) {
        t.addEventListener("click", function () { select(i); });
        t.addEventListener("keydown", function (e) {
          var n = null;
          if (e.key === "ArrowRight") n = (i + 1) % tabs.length;
          if (e.key === "ArrowLeft") n = (i - 1 + tabs.length) % tabs.length;
          if (e.key === "Home") n = 0;
          if (e.key === "End") n = tabs.length - 1;
          if (n !== null) { e.preventDefault(); select(n); tabs[n].focus(); }
        });
      });
      select(0);
    }

    /* ---------- install CTA + outbound tracking ---------- */
    document.querySelectorAll('a[href^="/docs/install/"]').forEach(function (a) {
      a.addEventListener("click", function () { track("install_cta_click", { href: a.getAttribute("href") }); });
    });
    document.querySelectorAll("a[data-outbound]").forEach(function (a) {
      a.addEventListener("click", function () {
        var host = a.hostname || (a.href.match(/^https?:\/\/([^\/]+)/) || [])[1] || "";
        if (host.indexOf("github.com") !== -1) track("outbound_github", { href: a.href });
        else if (host.indexOf("huggingface.co") !== -1) track("outbound_huggingface", { href: a.href });
      });
    });
    document.querySelectorAll('.lang-switch a').forEach(function (a) {
      a.addEventListener("click", function () { track("lang_switch", { to: a.getAttribute("hreflang") }); });
    });

    /* ---------- demo video ---------- */
    var video = document.querySelector("video[data-demo]");
    if (video) {
      var played = false;
      video.addEventListener("play", function () { if (!played) { played = true; track("demo_play"); } });
      var playedPct = {};
      video.addEventListener("timeupdate", function () {
        if (!video.duration) return;
        var p = Math.floor((video.currentTime / video.duration) * 100);
        [25, 50, 75].forEach(function (m) {
          if (p >= m && !playedPct[m]) { playedPct[m] = 1; track("demo_" + m); }
        });
      });
    }
    document.querySelectorAll("a[data-seek]").forEach(function (a) {
      a.addEventListener("click", function (e) {
        if (!video) return;
        e.preventDefault();
        var t = parseFloat(a.getAttribute("data-seek"));
        video.currentTime = t;
        video.play().catch(function () {});
        video.scrollIntoView({ block: "center" });
      });
    });

    /* ---------- services enquiry form ---------- */
    var form = document.getElementById("enquiry-form");
    if (form) {
      var t0 = Date.now();
      form.addEventListener("submit", function (e) {
        e.preventDefault();
        var status = form.querySelector("[data-form-status]");
        function show(msg, kind) {
          if (!status) return;
          status.hidden = false;
          status.className = "form-status form-status--" + kind;
          status.textContent = msg;
        }
        /* honeypot: bots fill it, humans never see it */
        if (form.querySelector('input[name="company_website"]')) {
          var hp = form.querySelector('input[name="company_website"]').value;
          if (hp) { show("Sent. You will get an answer within two working days.", "ok"); return; }
        }
        var email = form.querySelector('input[name="email"]');
        var name = form.querySelector('input[name="name"]');
        var consent = form.querySelector('input[name="consent"]');
        var L = form.getAttribute("data-locale") === "es";
        if (!name || !name.value.trim()) { show(L ? "Este campo es obligatorio." : "This field is required.", "err"); name && name.focus(); return; }
        if (!email || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email.value)) { show(L ? "Escribe un correo válido." : "Enter a valid email address.", "err"); email.focus(); return; }
        if (consent && !consent.checked) { show(L ? "Acepta la política de privacidad para enviar." : "Please accept the privacy policy to send.", "err"); return; }
        if (Date.now() - t0 < 3000) { show(L ? "Enviado. Recibirás respuesta en dos días laborables." : "Sent. You will get an answer within two working days.", "ok"); return; }

        var data = {};
        form.querySelectorAll("input, textarea, select").forEach(function (el) {
          if (el.name && el.type !== "checkbox" && el.type !== "hidden") data[el.name] = el.value;
        });
        data.consent = consent ? consent.checked : false;

        function mailtoFallback() {
          var subject = L ? "Consulta sobre implantación de OdooClaw" : "Enquiry about deploying OdooClaw";
          var lines = [
            "Name: " + (data.name || ""),
            "Work email: " + (data.email || ""),
            "Company: " + (data.company || ""),
            "Odoo version: " + (data.version || ""),
            "",
            data.need || ""
          ];
          window.location.href = "mailto:hola@nicolasramos.es?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(lines.join("\n"));
          track("enquiry_submit", { via: "mailto" });
          show(L ? "Tu cliente de correo está abierto con la consulta lista para enviar. Respondemos en dos días laborables."
                 : "Your email client is open with the enquiry ready to send. We answer within two working days.", "ok");
        }

        if (FORM_ENDPOINT) {
          var btn = form.querySelector('[type="submit"]');
          if (btn) { btn.disabled = true; }
          fetch(FORM_ENDPOINT, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(data) })
            .then(function (r) {
              if (!r.ok) throw new Error("bad status");
              track("enquiry_submit", { via: "endpoint" });
              show(L ? "Enviado. Recibirás respuesta en dos días laborables." : "Sent. You will get an answer within two working days.", "ok");
              form.reset();
            })
            .catch(function () {
              if (btn) btn.disabled = false;
              track("enquiry_submit_failed");
              mailtoFallback();
            });
        } else {
          mailtoFallback();
        }
      });
    }

    /* ---------- release notes subscribe ---------- */
    var sub = document.getElementById("subscribe-form");
    if (sub) {
      sub.addEventListener("submit", function (e) {
        e.preventDefault();
        var email = sub.querySelector('input[type="email"]');
        var status = sub.querySelector("[data-sub-status]");
        var L = sub.getAttribute("data-locale") === "es";
        if (!email || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email.value)) {
          if (status) { status.hidden = false; status.className = "form-status form-status--err"; status.textContent = L ? "Escribe un correo válido." : "Enter a valid email address."; }
          email.focus();
          return;
        }
        function done(via) {
          track("subscribe_submit", { via: via });
          if (status) {
            status.hidden = false; status.className = "form-status form-status--ok";
            status.textContent = via === "mailto"
              ? (L ? "Tu cliente de correo está abierto con la solicitud lista. Un correo por versión, nada más." : "Your email client is open with the request ready to send. One email per release, nothing else.")
              : (L ? "Listo. Un correo por versión, nada más." : "Done. One email per release, nothing else.");
          }
          sub.reset();
        }
        if (SUBSCRIBE_ENDPOINT) {
          fetch(SUBSCRIBE_ENDPOINT, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ email: email.value }) })
            .then(function (r) { if (!r.ok) throw new Error("x"); done("endpoint"); }, function () { done("mailto"); window.location.href = "mailto:hola@nicolasramos.es?subject=" + encodeURIComponent("Release notes subscription: " + email.value); });
        } else {
          window.location.href = "mailto:hola@nicolasramos.es?subject=" + encodeURIComponent("Release notes subscription: " + email.value);
          done("mailto");
        }
      });
    }

    /* ---------- docs search (client side index, no third party) ---------- */
    var searchBox = document.getElementById("docs-search");
    if (searchBox) {
      var input = searchBox.querySelector("input");
      var results = searchBox.querySelector("[data-search-results]");
      var INDEX = [];
      try { INDEX = JSON.parse(searchBox.getAttribute("data-index") || "[]"); } catch (e) {}
      function render(q) {
        if (!results) return;
        if (!q) { results.innerHTML = ""; results.hidden = true; return; }
        var ql = q.toLowerCase();
        var hits = INDEX.filter(function (p) {
          return (p.title + " " + p.url).toLowerCase().indexOf(ql) !== -1;
        }).slice(0, 8);
        track("docs_search", { q: q });
        if (!hits.length) {
          results.innerHTML = '<p class="small">' + (searchBox.getAttribute("data-locale") === "es" ? "Sin resultados." : "No results.") + "</p>";
        } else {
          results.innerHTML = hits.map(function (p) {
            return '<a href="' + p.url + '">' + p.title + "</a>";
          }).join("");
        }
        results.hidden = false;
      }
      if (input) {
        input.addEventListener("input", function () { render(input.value.trim()); });
        input.addEventListener("focus", function () { if (input.value.trim()) render(input.value.trim()); });
      }
    }
  });
})();
