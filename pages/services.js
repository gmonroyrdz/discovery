async function fetchServices() {
    const res = await fetch('http://localhost:5000/services');
    const data = await res.json();
    const table = document.getElementById('service-table');

    table.innerHTML = '';
    
    const names = Object.keys(data);
    if(names.length === 0){
        table.innerHTML =`<tr><td colspan="3" class="py-3 px-6 text-center text-gray-500">No hay servicios activos </td></tr>`;
        return;
    }

    names.forEach(name => {
        const row = document.createElement('tr');
        row.innerHTML=`<td class="py-3 px-6">${name}</td> <td class="py-3 py-6">${data[name].ip}</td> <td class="py-3 px-6">${data[name].last_seen}`;
        table.appendChild(row);
    });
}
async function fetchSingleService(name) {
    const resultDiv = document.getElementById('search-result');
    resultDiv.innerHTML = "Buscando ...";
    try{
        const res = await fetch('http://localhost:5000/services/${name}');
        const data = await res.json();
        if(res.ok){
            resultDiv.innerHTML=`<div class="bg-green-100 text-green-800 p-4 rounded-lg shadow-md inline-block"> <p><strong>Nombre:</strong> ${data.name}</p> <p><strong>IP:${data.ip}</strong></p> <p><strong>Estado:${data.last_seen}</strong></p> </div>`;
        }else{
            resultDiv.innerHTML = `<div class="bg-red-100 text-red-800  p-4 rounded-lg shadow-md inline-block"> ${data.error} </div>`;
        }
    }catch(err){
        resultDiv.innerHTML = `<p class="text-red-600">Error al consultar el servicio.</p>`
    }
}
document.getElementById('search-form').addEventListener('submit', function(e){
    e.preventDefault();
    const name = document.getElementById('search-name').value.trim();
    if(name){
        fetchServices(name);
    }
});
setInterval(fetchServices, 5000);
window.onload = fetchServices;