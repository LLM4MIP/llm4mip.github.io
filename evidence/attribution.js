(function () {
  "use strict";
  const table = document.querySelector(".attribution-table");
  if (!table || !Array.isArray(window.INSTANCE_DATA)) return;

  const records = new Map(window.INSTANCE_DATA.map(record => [record.instance, record]));
  const header = document.createElement("th");
  header.scope = "col";
  header.className = "attribution-status";
  header.textContent = "Status";
  table.tHead.rows[0].cells[1].before(header);

  for (const row of table.tBodies[0].rows) {
    const record = records.get(row.id);
    const cell = row.insertCell(1);
    if (!record) {
      cell.textContent = "—";
      continue;
    }
    const badge = document.createElement("span");
    badge.className = `badge ${record.status}`;
    badge.textContent = record.statusLabel;
    cell.append(badge);
  }
}());
