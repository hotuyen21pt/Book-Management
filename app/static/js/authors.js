const authorsTable = document.getElementById('authors-table');
const modal = document.getElementById('modal');
const form = document.getElementById('author-form');
const modalTitle = document.getElementById('modal-title');
const nameInput = document.getElementById('name');
const idInput = document.getElementById('author-id');

// Load Authors
async function loadAuthors() {
    try {
        const authors = await Api.get('/authors/');
        authorsTable.innerHTML = authors.map(author => `
            <tr>
                <td>${author.id}</td>
                <td>${author.name}</td>
                <td style="text-align: right">
                    <button class="btn" style="color: var(--primary)" onclick="editAuthor(${author.id}, '${author.name}')">Edit</button>
                    <button class="btn" style="color: var(--danger)" onclick="deleteAuthor(${author.id})">Delete</button>
                </td>
            </tr>
        `).join('');
    } catch (error) {
        console.error('Failed to load authors', error);
        alert('Failed to load authors');
    }
}

// Show/Hide Modal
function showModal(isEdit = false) {
    modal.style.display = 'flex';
    if (!isEdit) {
        modalTitle.textContent = 'Add Author';
        form.reset();
        idInput.value = '';
    } else {
        modalTitle.textContent = 'Edit Author';
    }
}

function hideModal() {
    modal.style.display = 'none';
}

// Edit Author
window.editAuthor = (id, name) => {
    idInput.value = id;
    nameInput.value = name;
    showModal(true);
};

// Delete Author
window.deleteAuthor = async (id) => {
    if (!confirm('Are you sure you want to delete this author?')) return;
    try {
        await Api.delete(`/authors/${id}`);
        loadAuthors();
    } catch (error) {
        console.error('Failed to delete author', error);
        alert('Failed to delete author');
    }
};

// Submit Form
form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const id = idInput.value;
    const data = { name: nameInput.value };

    try {
        if (id) {
            await Api.put(`/authors/${id}`, data);
        } else {
            await Api.post('/authors/', data);
        }
        hideModal();
        loadAuthors();
    } catch (error) {
        console.error('Failed to save author', error);
        alert('Failed to save author');
    }
});

// Initial Load
loadAuthors();
