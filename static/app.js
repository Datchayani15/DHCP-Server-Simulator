async function requestIP(){
    const mac = document.getElementById('mac').value.trim();
    const hostname = document.getElementById('hostname').value.trim();
    if(!mac){ alert('Enter MAC'); return; }
    const res = await fetch('/api/request', {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({mac, hostname})});
    const data = await res.json();
    document.getElementById('result').innerText = JSON.stringify(data, null, 2);
    loadLeases();
}
async function releaseIP(){
    const mac = document.getElementById('mac').value.trim();
    if(!mac){ alert('Enter MAC'); return; }
    const res = await fetch('/api/release', {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({mac})});
    const data = await res.json();
    document.getElementById('result').innerText = JSON.stringify(data, null, 2);
    loadLeases();
}
async function loadLeases(){
    const res = await fetch('/api/leases');
    const data = await res.json();
    document.getElementById('leases_pre').innerText = JSON.stringify(data, null, 2);
}
