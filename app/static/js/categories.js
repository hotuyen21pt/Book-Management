const categoriesTable = document.getElementById('categories-table');
const modal = document.getElementById('modal');
const form = document.getElementById('category-form');
const modalTitle = document.getElementById('modal-title');
const nameInput = document.getElementById('name');
const idInput = document.getElementById('category-id');

// Load Categories
async function loadCategories() {
    try {
        const categories = await Api.get('/categories/');
        categoriesTable.innerHTML = categories.map(cat => `
            <tr>
                <td>${cat.id}</td>
                <td>${cat.name}</td>
                <td style="text-align: right">
                    <button class="btn" style="color: var(--primary)" onclick="editCategory(${cat.id}, '${cat.name}')">Edit</button>
                    <button class="btn" style="color: var(--danger)" onclick="deleteCategory(${cat.id})">Delete</button>
                </td>
            </tr>
        `).join('');
    } catch (error) {
        console.error('Failed to load categories', error);
        alert('Failed to load categories');
    }
}

// Show/Hide Modal
function showModal(isEdit = false) {
    modal.style.display = 'flex';
    if (!isEdit) {
        modalTitle.textContent = 'Add Category';
        form.reset();
        idInput.value = '';
    } else {
        modalTitle.textContent = 'Edit Category';
    }
}

function hideModal() {
    modal.style.display = 'none';
}

// Edit Category
window.editCategory = (id, name) => {
    idInput.value = id;
    nameInput.value = name;
    showModal(true);
};

// Delete Category
window.deleteCategory = async (id) => {
    if (!confirm('Are you sure you want to delete this category?')) return;
    try {
        await Api.delete(`/categories/${id}`);
        loadCategories();
    } catch (error) {
        console.error('Failed to delete category', error);
        alert('Failed to delete category');
    }
};

// Submit Form
form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const id = idInput.value;
    const data = { name: nameInput.value };

    try {
        if (id) {
            await Api.put(`/categories/${id}`, data);
        } else {
            await Api.post('/categories/', data);
        }
        hideModal();
        loadCategories();
    } catch (error) {
        console.error('Failed to save category', error);
        alert('Failed to save category');
    }
});

// Initial Load
loadCategories();
