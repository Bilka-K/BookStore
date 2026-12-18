const search = document.getElementById("search");
const genre = document.getElementById("genre");
const books = document.querySelectorAll(".book");
const empty = document.getElementById("empty");
const count = document.getElementById("count");

// Показываем книги, которые подходят и по поиску, и по жанру.
function filterBooks() {
  const text = search.value.trim().toLowerCase();
  let found = 0;

  for (const book of books) {
    const title = book.querySelector("h3").textContent.toLowerCase();
    const author = book.querySelector("p").textContent.toLowerCase();
    const matchesText = title.includes(text) || author.includes(text);
    const matchesGenre = genre.value === "" || book.dataset.genre === genre.value;

    if (matchesText && matchesGenre) {
      book.hidden = false;
      found++;
    } else {
      book.hidden = true;
    }
  }

  empty.hidden = found > 0;
}

search.addEventListener("input", filterBooks);
genre.addEventListener("change", filterBooks);

// Повторный клик убирает книгу из корзины.
for (const button of document.querySelectorAll(".book button")) {
  button.addEventListener("click", function () {
    const added = button.classList.toggle("added");
    button.textContent = added ? "Remove" : "Add to cart";
    count.textContent = document.querySelectorAll(".added").length;
  });
}
