const screen = document.getElementById("screen");
const warehouse = new URLSearchParams(location.search).get("w") || "KC1";
fetch(`/api/picklists/${warehouse}`)
  .then((r) => r.json())
  .then((lines) => {
    screen.innerHTML = lines
      .map((l) => `<div class="line">${l.bin} &middot; ${l.sku} &times; ${l.qty} (order ${l.order})</div>`)
      .join("");
  });
