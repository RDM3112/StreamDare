// Alterado para o teu novo endereço personalizado
const API = "http://projetos.local:8000";

async function loadChallenges() {
    const response = await fetch(`${API}/challenges`);
    const data = await response.json();
    const list = document.getElementById("challenge-list");
    list.innerHTML = "";

    data.forEach(challenge => {
        list.innerHTML += `
            <div class="challenge">
                <h3>${challenge.title}</h3>
                <p>💰 ${challenge.reward}€</p>
                <p>${challenge.type}</p>
            </div>
        `;
    });
}

async function createChallenge() {
    const title = document.getElementById("title").value;
    const reward = document.getElementById("reward").value;
    const type = document.getElementById("type").value;

    await fetch(`${API}/challenge`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            title,
            reward,
            type
        })
    });

    // Limpa os campos para poderes criar o próximo desafio sem texto antigo
    document.getElementById("title").value = "";
    document.getElementById("reward").value = "";

    loadChallenges();
}

loadChallenges();
