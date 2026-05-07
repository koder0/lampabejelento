function lekerdez(){
    fetch('http://127.0.0.1:8000/api/bejelentesek/').
    then(response => response.json()).
    then(data => {
        document.querySelector('#eredmeny').innerHTML+=`
        <table>
        <tr>
            <th>Időpont</th>
            <th>Házszám</th>
            <th>Lámpatestek száma</th>
            <th>Bejelentő</th>
            <th>Utca</th>
            <th>Város</th>
        </tr>
        `;
        data.forEach(bejelentes => {
            document.querySelector('#eredmeny').innerHTML+=`
            <tr>
                <td>${bejelentes.idopont}</td>
                <td>${bejelentes.hazszam}</td>
                <td>${bejelentes.lampatestek}</td>
                <td>${bejelentes.bejelento}</td>
                <td>${bejelentes.utca.utcaNev}</td>
                <td>${bejelentes.utca.varos.varosNev}</td>
            </tr>
            `;
        });
        document.querySelector('#eredmeny').innerHTML+=`</table>`;
    });
}

lekerdez();