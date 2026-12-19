/*
 * DeskWorld colorway picker.
 * One desk, four classic felts: Archivist Green, Detective Velvet, Letter Blue, Key Amber.
 * Each colorway pairs a desk felt sheet (~store/marketplace/desk/dressups/<felt>.dsc)
 * with a Mira sheet (~store/marketplace/mira/dressups/<mira>.dsc).
 * The choice is saved on the server in ~local/colorway.json and read back through /api/house.
 */
(function () {
  "use strict";

  let current = { felt: null, mira: null };

  async function getJson(url, opts) {
    const r = await fetch(url, opts);
    return r.json();
  }

  async function wearSheet(kind, id, previousId) {
    if (previousId && previousId !== id) {
      const old = document.getElementById("rx-dress-" + kind + "-" + previousId);
      if (old) old.remove();
    }
    if (!id) return;
    const j = await getJson("/api/marketplace/" + kind + "/dressups/" + encodeURIComponent(id));
    if (!j || !j.ok || j.css == null) return;
    let tag = document.getElementById("rx-dress-" + kind + "-" + id);
    if (!tag) {
      tag = document.createElement("style");
      tag.id = "rx-dress-" + kind + "-" + id;
      tag.setAttribute("data-dressup", kind + "-" + id);
      document.head.appendChild(tag);
    }
    tag.textContent = String(j.css);
    // keep this sheet last so it wins over anything loaded earlier
    document.head.appendChild(tag);
  }

  async function applyColorway(cw) {
    if (!cw) return;
    const prev = current;
    document.body.setAttribute("data-felt", cw.felt);
    await wearSheet("desk", cw.felt, prev.felt);
    await wearSheet("mira", cw.mira, prev.mira);
    current = { felt: cw.felt, mira: cw.mira };
    const sel = document.getElementById("colorwayPicker");
    if (sel && sel.value !== cw.id) sel.value = cw.id;
  }

  async function boot() {
    const sel = document.getElementById("colorwayPicker");
    if (!sel) return;
    let j;
    try {
      j = await getJson("/api/colorways");
    } catch (_) {
      return;
    }
    if (!j || !j.ok) return;
    sel.innerHTML = "";
    for (const cw of j.colorways || []) {
      const opt = document.createElement("option");
      opt.value = cw.id;
      opt.textContent = cw.label;
      sel.appendChild(opt);
    }
    const active = j.active || {};
    sel.value = active.id || "";
    // bootHouseDress already applied the saved sheets; remember them so a switch removes them.
    current = { felt: document.body.getAttribute("data-felt") || active.felt, mira: active.mira };
    sel.addEventListener("change", async () => {
      const id = sel.value;
      try {
        const r = await getJson("/api/colorway", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ id: id }),
        });
        if (r && r.ok) await applyColorway(r.colorway);
      } catch (_) {}
    });
    // swallow desk drag / shortcuts while using the picker
    for (const ev of ["pointerdown", "mousedown", "keydown"]) {
      sel.addEventListener(ev, (e) => e.stopPropagation());
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", () => window.setTimeout(boot, 0));
  } else {
    window.setTimeout(boot, 0);
  }
})();
