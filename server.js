const express = require("express");


let port = 3000;
//создаем объект приложения
const app = express();


//базовый вид обработчика для маршрута "/"
app.get("/", function (req, res) {
    
    res.send("<h2>Базовый ответ</h2>");

});


console.log(`http://localhost:${port}/`);
app.listen(port);