async function loadLeases(){
    const res = await fetch('/api/leases');
    const data = await res.json();
    const tbody = document.querySelector('#leases_table tbody');
    tbody.innerHTML = '';
    (data.leases || []).forEach(l => {
        const tr = document.createElement('tr');
        const a_at = new Date((l.allocated_at||0)*1000).toUTCString();
        const exp = new Date((l.expiry||0)*1000).toUTCString();
        tr.innerHTML = `<td>${l.mac||''}</td><td>${l.ip||''}</td><td>${l.hostname||''}</td><td>${a_at}</td><td>${exp}</td>`;
        tbody.appendChild(tr);
    });
}
// load when page opens
loadLeases();
