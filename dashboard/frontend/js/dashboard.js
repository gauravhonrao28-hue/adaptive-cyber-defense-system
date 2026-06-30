const ctx = document
.getElementById("attackChart");

const chart = new Chart(ctx, {

type: "line",

data: {

labels: [],

datasets: [

{

label: "Attack Count",

data: []

}

]

}

});

async function updateDashboard(){

const response =
await fetch(
"https://cyber-defense-system.onrender.com/stats"
);

const data =
await response.json();

document
.getElementById("attacks")
.innerText =
data.active_attacks;

document
.getElementById("blocked")
.innerText =
data.blocked_ips;

document
.getElementById("threat")
.innerText =
data.threat_level;

chart.data.labels.push(
new Date()
.toLocaleTimeString()
);

chart.data.datasets[0]
.data.push(
data.active_attacks
);

chart.update();

}

setInterval(
updateDashboard,
3000
);