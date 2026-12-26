const express = require("express");

let books = [
    {id: 1, book: "Начало после конца"},
    {id: 2, book: "Теневой раб"},
    {id: 3, book: "Повелитель тайн"}
];

let port = 3000;
//создаем объект приложения
const app = express();


//базовый вид обработчика для маршрута "/"
app.get("/", function (req, res) {
    res.send("<h2>Базовый ответ</h2>");
});

app.get("/books", function (req, res){
    res.status(200).json(books);
});




console.log(`http://localhost:${port}/`);
app.listen(port);