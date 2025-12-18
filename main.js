const apiUrl = "http://127.0.0.1:8000/products";

// Load products
function loadProducts() {
    axios.get(apiUrl)
        .then(res => {
            const productsList = document.getElementById("products-list");
            productsList.innerHTML = "";
            res.data.forEach(product => {
                const li = document.createElement("li");
                li.textContent = `${product.name} - $${product.price} (${product.quantity})`;
                productsList.appendChild(li);
            });
        })
        .catch(err => console.error(err));
}

// Add new product
document.getElementById("product-form").addEventListener("submit", e => {
    e.preventDefault();
    const name = document.getElementById("name").value;
    const price = parseFloat(document.getElementById("price").value);
    const quantity = parseInt(document.getElementById("quantity").value);

    axios.post(apiUrl, { name, price, quantity })
        .then(() => {
            loadProducts();
            e.target.reset();
        })
        .catch(err => console.error(err));
});

// Initial load
loadProducts();
