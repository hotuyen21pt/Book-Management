const booksTable = document.getElementById('books-table');
const modal = document.getElementById('modal');
const form = document.getElementById('book-form');
const modalTitle = document.getElementById('modal-title');
const idInput = document.getElementById('book-id');
const titleInput = document.getElementById('title');
const authorInput = document.getElementById('author');
const categoryInput = document.getElementById('categories');
const descInput = document.getElementById('description');
const goodreadsInput = document.getElementById('goodreads');

let authorsMap = {};
let categoriesMap = {};

// Load Authors and Categories
async function loadData() {
    try {
        const [authors, categories] = await Promise.all([
            Api.get('/authors/'),
            Api.get('/categories/')
        ]);

        authorsMap = authors.reduce((acc, author) => {
            acc[author.id] = author.name;
            return acc;
        }, {});

        authorInput.innerHTML = '<option value="">Select Author</option>' +
            authors.map(author => `<option value="${author.id}">${author.name}</option>`).join('');

        categoriesMap = categories.reduce((acc, cat) => {
            acc[cat.id] = cat.name;
            return acc;
        }, {});

        categoryInput.innerHTML = categories.map(cat => `<option value="${cat.id}">${cat.name}</option>`).join('');

    } catch (error) {
        console.error('Failed to load data', error);
    }
}

// Load Books
async function loadBooks() {
    try {
        const books = await Api.get('/books/');
        booksTable.innerHTML = books.map(book => {
            const authorName = authorsMap[book.author_id] || book.author_id;
            return `
            <tr>
                <td>${book.id}</td>
                <td>${book.title}</td>
                <td>${authorName}</td>
                <td>${book.description || ''}</td>
                <td style="text-align: right">
                    <button class="btn" style="color: var(--primary)" onclick="editBook(${book.id})">Edit</button>
                    <button class="btn" style="color: var(--danger)" onclick="deleteBook(${book.id})">Delete</button>
                </td>
            </tr>
        `}).join('');
    } catch (error) {
        console.error('Failed to load books', error);
        alert('Failed to load books');
    }
}

// Show/Hide Modal
function showModal(isEdit = false) {
    modal.style.display = 'flex';
    if (!isEdit) {
        modalTitle.textContent = 'Add Book';
        form.reset();
        idInput.value = '';
        // Reset categories selection
        Array.from(categoryInput.options).forEach(opt => opt.selected = false);
    } else {
        modalTitle.textContent = 'Edit Book';
    }
}

function hideModal() {
    modal.style.display = 'none';
}

// Edit Book
window.editBook = async (id) => {
    try {
        const book = await Api.get(`/books/${id}`);
        idInput.value = book.id;
        titleInput.value = book.title;
        authorInput.value = book.author_id;
        descInput.value = book.description || '';
        goodreadsInput.value = book.goodreads_url || '';

        // Select categories
        const bookCategoryIds = book.categories ? book.categories.map(c => c.id) : [];
        Array.from(categoryInput.options).forEach(opt => {
            opt.selected = bookCategoryIds.includes(parseInt(opt.value));
        });

        showModal(true);
    } catch (error) {
        console.error('Failed to fetch book details', error);
        alert('Failed to fetch book details');
    }
};

// Delete Book
window.deleteBook = async (id) => {
    if (!confirm('Are you sure you want to delete this book?')) return;
    try {
        await Api.delete(`/books/${id}`);
        loadBooks();
    } catch (error) {
        console.error('Failed to delete book', error);
        alert('Failed to delete book');
    }
};

// Submit Form
form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const id = idInput.value;
    const selectedCategories = Array.from(categoryInput.selectedOptions).map(opt => parseInt(opt.value));

    // Convert author_id to integer
    const authorId = parseInt(authorInput.value);

    const data = {
        title: titleInput.value,
        author_id: authorId,
        description: descInput.value,
        goodreads_url: goodreadsInput.value,
        category_ids: selectedCategories
    };

    try {
        if (id) {
            await Api.put(`/books/${id}`, data);
        } else {
            await Api.post('/books/', data);
        }
        hideModal();
        loadBooks();
    } catch (error) {
        console.error('Failed to save book', error);
        alert('Failed to save book');
    }
});

// Initial Load
(async () => {
    await loadData();
    await loadBooks();
})();
