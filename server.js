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

app.get("/books/:id", function(req, res){
    const id = Number(req.params.id);

    const book = books.find(b => b.id === id);

    if (!book){
        res.status(404).json({error: "Не найдено книги с таким id"});
    }

    res.json(book);

});




console.log(`http://localhost:${port}/books`);
app.listen(port);