const express = require("express");


const urlencoderParser = express.urlencoded({extended: false});

let books = [
    {id: 1, book: "Начало после конца"},
    {id: 2, book: "Теневой раб"},
    {id: 3, book: "Повелитель тайн"}
];
let port = 3000;
let nextIndex = 4;


const app = express();

app.use((req, res, next) => {
    res.set('Access-Control-Allow-Origin', '*');
    res.set('Access-Control-Allow-Methods', 'GET,POST,PUT,PATCH,DELETE,OPTIONS');
    res.set('Access-Control-Allow-Headers', 'Content-Type');
    if (req.method === 'OPTIONS') return res.sendStatus(204);
    next();
});


//базовый вид обработчика для маршрута "/"
app.get("/", function (req, res) {
    res.send("<h2>Базовый ответ</h2>");
});

app.get("/books", function (req, res){
    res.status(200).json(books);
});

app.get("/books/add", function(req, res){
    res.sendFile(__dirname + "/index.html");
});

function validateId(req, res, next){
    const id = Number(req.params.id);
    if(!Number.isInteger(id) || id <= 0){
        return res.status(400).json({error: "id должен быть положительным целым числом"});
    }

    req.bookId = id;
    next();
}

app.get("/books/:id", validateId, (req, res) => {

    const book = books.find(b => b.id === req.bookId);

    if (!book){
       return res.status(404).json({error: "Не найдено книги с таким id"});
    }

    res.json(book);
});

app.post("/post", urlencoderParser, function(req, res){
    if(!req.body){
        return res.sendStatus(400);
    }
    
    const title = req.body && req.body.bookName;
    const newBook = {id: nextIndex++, book:title.trim()};

    books.push(newBook);

    res.redirect("/books");
});

app.delete("/books/:id", validateId, function(req, res) {
    const index = books.findIndex(b => b.id === req.bookId);

    if (index === -1) {
        return res.status(404).json({ error: "Не найдено книги с таким id" });
    }

    const deletedBook = books.splice(index, 1)[0];
    res.status(200).json({ message: "Книга удалена", deleted: deletedBook });
});

console.log(`http://localhost:${port}/books`);
app.listen(port);