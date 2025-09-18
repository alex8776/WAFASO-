document.getElementById("SignUp").addEventListener("click", async (e) => {
     e.preventDefault();
    const nom = document.getElementById("nom").value;
    let pass1 = document.getElementById("pass1").value;
    let pass2 = document.getElementById("pass2").value;
    let passw;
    const country = document.getElementById("country").value;
    const sexe = document.getElementById("sexe").value;
    const errorMsg = document.getElementById("errorMsg").value;

    if(pass1 !== pass2){
        document.getElementById("errorMsg").textContent = "Les Mots de pass ne sont pas coérants !";

    }else{
        passw = pass1
    }

    try{
        const response = await fetch("http://127.0.0.1:8000/inscription", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ nom, passw, country, sexe })
        });

        const data = await response.json();
        alert(`${nom} Votre compte à été créé avec succes !`);

    }catch (err) {
        console.error("Erreur Réseau :", err);
        alert("Impossible de contacter le serveur !");

    }
});