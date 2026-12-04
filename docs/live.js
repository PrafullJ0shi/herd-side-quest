// Optional live strip. Reads the Herd site's public meter file in the browser and prints what it finds.
// If the file cannot be fetched, it says so. It never shows a stored or made-up reading.
(function () {
  var box = document.getElementById("live");
  var out = document.getElementById("live-out");
  if (!box || !out || !window.fetch) return;
  function el(tag, text) { var n = document.createElement(tag); if (text != null) n.textContent = text; return n; }
  function fail() {
    out.textContent = "";
    var p = el("p", "The Herd meter file could not be loaded from this browser. Open the ");
    p.className = "small";
    var a = el("a", "Herd live page"); a.href = "https://prafullj0shi.github.io/herd-of-top-traders/";
    p.appendChild(a); p.appendChild(document.createTextNode(" for the current reading."));
    out.appendChild(p);
  }
  fetch(box.getAttribute("data-src"), { cache: "no-cache" })
    .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(function (d) {
      var coins = d && d.coins; if (!coins) throw new Error("shape");
      var t = el("table");
      var cap = el("caption", "Meter reading, built " + (d.built_at_ist || "at an unknown time") + ". " + (d.label || ""));
      t.appendChild(cap);
      var hr = el("tr");
      ["Coin", "Reading", "Score", "Inputs with data", "Mark price"].forEach(function (h) { hr.appendChild(el("th", h)); });
      var th = el("thead"); th.appendChild(hr); t.appendChild(th);
      var tb = el("tbody"), n = 0;
      ["HYPE", "SOL"].forEach(function (k) {
        var c = coins[k]; if (!c) return; n++;
        var tr = el("tr");
        var score = typeof c.score === "number" ? (c.score > 0 ? "+" : "") + c.score.toFixed(1) : "n/a";
        var cells = [k, c.label || "n/a", score, (c.inputs_used != null ? c.inputs_used + " of " + c.inputs_total : "n/a"),
                     typeof c.mark === "number" ? String(c.mark) : "n/a"];
        cells.forEach(function (v, i) { var td = el("td", v); if (i === 1) td.style.fontWeight = "600"; tr.appendChild(td); });
        tb.appendChild(tr);
      });
      if (!n) throw new Error("no coins");
      t.appendChild(tb);
      var w = el("div"); w.className = "tw"; w.appendChild(t);
      out.textContent = ""; out.appendChild(w);
    })
    .catch(fail);
})();
