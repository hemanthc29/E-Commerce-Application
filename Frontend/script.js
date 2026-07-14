// Centralized E-Commerce JavaScript Architecture - Ultra Attractive Version

const API_BASE_URL = 'http://127.0.0.1:8000';

// Global App State
const state = {
    customer: JSON.parse(localStorage.getItem('currentUser')) || {
        customer_id: 101,
        full_name: 'Rahul Sharma',
        email: 'rahul@gmail.com',
        phone: '9876543210',
        address: 'Hyderabad'
    },
    products: [],
    categories: [],
    cart: [],
    orders: [],
    wishlist: JSON.parse(localStorage.getItem('wishlist')) || [],
    theme: localStorage.getItem('theme') || 'dark'
};

// Initialize Application
document.addEventListener('DOMContentLoaded', () => {
    initTheme();
    updateUserNav();
    fetchCartItems();
    
    const path = window.location.pathname;
    if (path.includes('index.html') || path.endsWith('/')) {
        loadHomePage();
    } else if (path.includes('products.html')) {
        loadProductsPage();
    } else if (path.includes('cart.html')) {
        renderCartPage();
    } else if (path.includes('checkout.html')) {
        renderCheckoutPage();
    } else if (path.includes('orders.html')) {
        renderOrdersPage();
    } else if (path.includes('dashboard.html')) {
        renderDashboardPage();
    }
});

// Toast Manager
function showToast(message, type = 'info') {
    let container = document.getElementById('toast-container');
    if (!container) {
        container = document.createElement('div');
        container.id = 'toast-container';
        document.body.appendChild(container);
    }
    const toast = document.createElement('div');
    toast.className = `toast ${type}`;
    let icon = type === 'success' ? 'fa-check-circle' : (type === 'error' ? 'fa-exclamation-circle' : 'fa-info-circle');
    toast.innerHTML = `<i class="fas ${icon}"></i> <span>${message}</span>`;
    container.appendChild(toast);
    setTimeout(() => toast.remove(), 3500);
}

// Theme Toggle
function initTheme() {
    document.documentElement.setAttribute('data-theme', state.theme);
    const themeBtn = document.getElementById('themeToggleBtn');
    if (themeBtn) {
        themeBtn.innerHTML = state.theme === 'dark' ? '<i class="fas fa-sun"></i>' : '<i class="fas fa-moon"></i>';
        themeBtn.onclick = () => {
            state.theme = state.theme === 'dark' ? 'light' : 'dark';
            localStorage.setItem('theme', state.theme);
            document.documentElement.setAttribute('data-theme', state.theme);
            themeBtn.innerHTML = state.theme === 'dark' ? '<i class="fas fa-sun"></i>' : '<i class="fas fa-moon"></i>';
        };
    }
}

// Navigation User Sync
function updateUserNav() {
    const userDisplay = document.getElementById('navUserDisplay');
    if (userDisplay) {
        if (state.customer && state.customer.full_name) {
            userDisplay.innerHTML = `<a href="dashboard.html" style="font-weight:700; color:var(--accent-primary); display:flex; align-items:center; gap:6px;"><i class="fas fa-user-circle" style="font-size:1.3rem;"></i> ${state.customer.full_name.split(' ')[0]}</a>`;
        } else {
            userDisplay.innerHTML = `<a href="login.html" style="font-weight:600; color:var(--text-secondary); display:flex; align-items:center; gap:6px;"><i class="fas fa-sign-in-alt"></i> Login</a>`;
        }
    }
}

// API Fetch Core Utility
async function apiFetch(endpoint, method = 'GET', body = null) {
    try {
        const options = {
            method: method,
            headers: { 'Content-Type': 'application/json' }
        };
        if (body) options.body = JSON.stringify(body);
        const response = await fetch(`${API_BASE_URL}${endpoint}`, options);
        if (!response.ok) throw new Error(`HTTP Error ${response.status}`);
        return await response.json();
    } catch (err) {
        console.error(`API Error on ${endpoint}:`, err);
        throw err;
    }
}

async function fetchCartItems() {
    try {
        const items = await apiFetch('/cart/');
        state.cart = Array.isArray(items) ? items : [];
        updateCartBadge();
    } catch (e) {
        console.warn('Backend API connection starting up...');
    }
}

function updateCartBadge() {
    const countBadge = document.getElementById('cartBadge');
    if (countBadge) {
        const totalQty = state.cart.reduce((sum, item) => sum + item.quantity, 0);
        countBadge.innerText = totalQty;
    }
}

// Wishlist Manager
function toggleWishlist(productId) {
    const idx = state.wishlist.indexOf(productId);
    if (idx > -1) {
        state.wishlist.splice(idx, 1);
        showToast('Removed from Wishlist', 'info');
    } else {
        state.wishlist.push(productId);
        showToast('Added to Wishlist!', 'success');
    }
    localStorage.setItem('wishlist', JSON.stringify(state.wishlist));
    const btn = document.getElementById(`wish-btn-${productId}`);
    if (btn) btn.classList.toggle('active');
}

// Add Item To Cart
async function addToCart(product) {
    try {
        const existing = state.cart.find(c => c.product_name === product.product_name);
        if (existing) {
            const newQty = existing.quantity + 1;
            await apiFetch(`/cart/update/${existing.cart_id}/`, 'PUT', {
                quantity: newQty,
                price: product.price
            });
            showToast(`Updated quantity for ${product.product_name}`, 'success');
        } else {
            const newCartId = 400 + Date.now() % 1000;
            await apiFetch('/cart/add/', 'POST', {
                cart_id: newCartId,
                customer_name: state.customer.full_name || 'Rahul Sharma',
                product_name: product.product_name,
                quantity: 1,
                price: product.price,
                total_price: product.price
            });
            showToast(`Added ${product.product_name} to cart!`, 'success');
        }
        await fetchCartItems();
    } catch (err) {
        showToast('Failed to update cart. Check server status.', 'error');
    }
}

// -------------------------------------------------------------
// PAGE HANDLERS
// -------------------------------------------------------------

// 1. HOME PAGE
async function loadHomePage() {
    try {
        const [categories, products] = await Promise.all([
            apiFetch('/categories/'),
            apiFetch('/products/')
        ]);
        state.categories = categories;
        state.products = products;
        
        renderCategoriesGrid(categories.slice(0, 4));
        renderProductsGrid(products.slice(0, 4), 'featuredProductsContainer');
    } catch (err) {
        console.error('Home load error:', err);
    }
}

function renderCategoriesGrid(catList) {
    const container = document.getElementById('categoriesContainer');
    if (!container) return;
    const icons = ['fa-laptop', 'fa-tshirt', 'fa-couch', 'fa-book'];
    container.innerHTML = catList.map((cat, i) => `
        <div class="category-card" onclick="window.location.href='products.html?category=${encodeURIComponent(cat.category_name)}'">
            <div class="category-icon"><i class="fas ${icons[i % icons.length]}"></i></div>
            <h3>${cat.category_name}</h3>
            <p>${cat.description}</p>
        </div>
    `).join('');
}

function renderProductsGrid(productList, containerId = 'productsContainer') {
    const container = document.getElementById(containerId);
    if (!container) return;
    
    if (!productList || productList.length === 0) {
        container.innerHTML = `<div style="grid-column: 1/-1; text-align: center; padding: 48px; color: var(--text-muted); font-size: 1.05rem;">No products found matching your search.</div>`;
        return;
    }
    
    container.innerHTML = productList.map(p => {
        const isWish = state.wishlist.includes(p.product_id);
        return `
        <div class="product-card">
            <span class="product-badge">${p.category}</span>
            <button id="wish-btn-${p.product_id}" class="wishlist-btn ${isWish ? 'active' : ''}" onclick="toggleWishlist(${p.product_id})">
                <i class="fas fa-heart"></i>
            </button>
            <img class="product-img" src="${p.image_url || 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?auto=format&fit=crop&w=600&q=80'}" alt="${p.product_name}" />
            <div class="product-body">
                <div class="product-brand">${p.brand || 'Premium'}</div>
                <h3 class="product-title">${p.product_name}</h3>
                <div class="product-rating">
                    <i class="fas fa-star"></i>
                    <i class="fas fa-star"></i>
                    <i class="fas fa-star"></i>
                    <i class="fas fa-star"></i>
                    <i class="fas fa-star-half-alt"></i>
                    <span style="color: var(--text-muted); font-size: 0.82rem; margin-left: 6px;">(4.9)</span>
                </div>
                <div class="product-footer">
                    <div class="product-price">₹${p.price.toLocaleString('en-IN')}</div>
                    <button class="btn btn-primary" style="padding: 8px 18px; font-size: 0.88rem;" onclick='addToCart(${JSON.stringify(p)})'>
                        <i class="fas fa-cart-plus"></i> Add
                    </button>
                </div>
            </div>
        </div>
    `}).join('');
}

// 2. PRODUCTS PAGE
async function loadProductsPage() {
    try {
        const [categories, products] = await Promise.all([
            apiFetch('/categories/'),
            apiFetch('/products/')
        ]);
        state.categories = categories;
        state.products = products;
        
        const catSelect = document.getElementById('categoryFilter');
        if (catSelect) {
            catSelect.innerHTML = `<option value="">All Categories</option>` +
                categories.map(c => `<option value="${c.category_name}">${c.category_name}</option>`).join('');
            
            const params = new URLSearchParams(window.location.search);
            const selectedCat = params.get('category');
            const searchParam = params.get('search');
            if (selectedCat) catSelect.value = selectedCat;
            if (searchParam && document.getElementById('searchInput')) {
                document.getElementById('searchInput').value = searchParam;
            }
        }

        filterAndRenderProducts();

        document.getElementById('searchInput')?.addEventListener('input', filterAndRenderProducts);
        document.getElementById('categoryFilter')?.addEventListener('change', filterAndRenderProducts);
        document.getElementById('sortSelect')?.addEventListener('change', filterAndRenderProducts);
    } catch (err) {
        console.error('Products load error:', err);
    }
}

function filterAndRenderProducts() {
    let filtered = [...state.products];
    const searchVal = document.getElementById('searchInput')?.value.toLowerCase() || '';
    const catVal = document.getElementById('categoryFilter')?.value || '';
    const sortVal = document.getElementById('sortSelect')?.value || '';
    
    if (searchVal) {
        filtered = filtered.filter(p => 
            p.product_name.toLowerCase().includes(searchVal) || 
            p.brand.toLowerCase().includes(searchVal) ||
            p.description.toLowerCase().includes(searchVal)
        );
    }
    
    if (catVal) filtered = filtered.filter(p => p.category === catVal);
    
    if (sortVal === 'low-high') filtered.sort((a, b) => a.price - b.price);
    else if (sortVal === 'high-low') filtered.sort((a, b) => b.price - a.price);
    
    renderProductsGrid(filtered, 'productsCatalogContainer');
}

// 3. SHOPPING CART PAGE (ATTRACTIVE REDESIGN)
async function renderCartPage() {
    await fetchCartItems();
    const container = document.getElementById('cartTableBody');
    const summaryContainer = document.getElementById('cartSummaryContainer');
    
    if (!container || !summaryContainer) return;
    
    if (state.cart.length === 0) {
        container.innerHTML = `<tr><td colspan="5" style="text-align:center; padding: 60px; color: var(--text-muted); font-size: 1.1rem;">Your shopping cart is currently empty.<br><a href="products.html" class="btn btn-primary" style="margin-top:20px;"><i class="fas fa-store"></i> Browse Catalog</a></td></tr>`;
        summaryContainer.innerHTML = '';
        return;
    }
    
    // Find matching image thumbnail if product loaded
    if (state.products.length === 0) {
        try { state.products = await apiFetch('/products/'); } catch(e){}
    }

    let subtotal = 0;
    container.innerHTML = state.cart.map(item => {
        subtotal += item.total_price;
        const matchedProduct = state.products.find(p => p.product_name === item.product_name);
        const imgUrl = matchedProduct ? matchedProduct.image_url : 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?auto=format&fit=crop&w=200&q=80';
        
        return `
            <tr>
                <td>
                    <div class="cart-product-cell">
                        <img class="cart-product-img" src="${imgUrl}" alt="${item.product_name}" />
                        <div>
                            <div class="cart-product-title">${item.product_name}</div>
                            <div class="cart-product-meta">Ref ID: #${item.cart_id}</div>
                        </div>
                    </div>
                </td>
                <td style="font-weight:600;">₹${item.price.toLocaleString('en-IN')}</td>
                <td>
                    <div class="qty-pill">
                        <button class="qty-btn-sub" onclick="updateCartItemQty(${item.cart_id}, ${item.quantity - 1}, ${item.price})">-</button>
                        <span style="font-weight:800; min-width:16px; text-align:center;">${item.quantity}</span>
                        <button class="qty-btn-sub" onclick="updateCartItemQty(${item.cart_id}, ${item.quantity + 1}, ${item.price})">+</button>
                    </div>
                </td>
                <td><span class="price-text">₹${item.total_price.toLocaleString('en-IN')}</span></td>
                <td>
                    <button class="delete-btn" onclick="removeCartItem(${item.cart_id})" title="Remove Item">
                        <i class="fas fa-trash-alt"></i>
                    </button>
                </td>
            </tr>
        `;
    }).join('');
    
    const shipping = subtotal > 50000 ? 0 : 499;
    const grandTotal = subtotal + shipping;
    
    summaryContainer.innerHTML = `
        <div class="cart-summary-sticky">
            <div class="summary-title">
                <span>Order Summary</span>
                <i class="fas fa-receipt" style="color:var(--accent-primary);"></i>
            </div>
            <div class="summary-row"><span>Cart Subtotal</span><span>₹${subtotal.toLocaleString('en-IN')}</span></div>
            <div class="summary-row"><span>Shipping Charges</span><span>${shipping === 0 ? '<span style="color:var(--success); font-weight:800;">FREE</span>' : '₹' + shipping}</span></div>
            <div class="summary-divider"></div>
            <div class="summary-total">
                <span>Total Amount</span>
                <span class="price-text" style="font-size:1.5rem;">₹${grandTotal.toLocaleString('en-IN')}</span>
            </div>
            <a href="checkout.html" class="btn btn-primary" style="width: 100%; justify-content: center; margin-top: 24px; padding: 14px;">
                Proceed to Checkout <i class="fas fa-arrow-right"></i>
            </a>
        </div>
    `;
}

async function updateCartItemQty(cartId, newQty, price) {
    if (newQty <= 0) {
        await removeCartItem(cartId);
        return;
    }
    try {
        await apiFetch(`/cart/update/${cartId}/`, 'PUT', {
            quantity: newQty,
            price: price
        });
        await renderCartPage();
    } catch (err) {
        showToast('Failed to update quantity', 'error');
    }
}

async function removeCartItem(cartId) {
    try {
        await apiFetch(`/cart/delete/${cartId}/`, 'DELETE');
        showToast('Item removed from cart', 'info');
        await renderCartPage();
    } catch (err) {
        showToast('Failed to remove item', 'error');
    }
}

// 4. CHECKOUT PAGE
async function renderCheckoutPage() {
    await fetchCartItems();
    const itemsContainer = document.getElementById('checkoutItemsList');
    const totalDisplay = document.getElementById('checkoutGrandTotal');
    
    if (!itemsContainer || !totalDisplay) return;
    
    if (state.cart.length === 0) {
        window.location.href = 'cart.html';
        return;
    }
    
    let subtotal = 0;
    itemsContainer.innerHTML = state.cart.map(item => {
        subtotal += item.total_price;
        return `
            <div class="summary-row">
                <span style="font-weight:600;">${item.product_name} (x${item.quantity})</span>
                <span style="font-weight:800; color:var(--accent-primary);">₹${item.total_price.toLocaleString('en-IN')}</span>
            </div>
        `;
    }).join('');
    
    const shipping = subtotal > 50000 ? 0 : 499;
    const total = subtotal + shipping;
    totalDisplay.innerText = `₹${total.toLocaleString('en-IN')}`;
    
    const form = document.getElementById('checkoutForm');
    if (form) {
        form.onsubmit = async (e) => {
            e.preventDefault();
            const paymentMethod = document.querySelector('input[name="payment_method"]:checked')?.value || 'UPI';
            const newOrderId = 500 + Date.now() % 1000;
            const orderData = {
                order_id: newOrderId,
                customer_name: state.customer.full_name || 'Rahul Sharma',
                order_date: new Date().toISOString().split('T')[0],
                total_amount: total,
                payment_method: paymentMethod,
                payment_status: paymentMethod === 'Cash on Delivery' ? 'Pending' : 'Paid',
                delivery_status: 'Processing'
            };
            
            try {
                await apiFetch('/orders/add/', 'POST', orderData);
                for (let c of state.cart) {
                    await apiFetch(`/cart/delete/${c.cart_id}/`, 'DELETE');
                }
                showToast('Order confirmed successfully!', 'success');
                setTimeout(() => window.location.href = 'orders.html', 1500);
            } catch (err) {
                showToast('Order processing failed. Try again.', 'error');
            }
        };
    }
}

// 5. ORDERS & TIMELINE TRACKING PAGE (ATTRACTIVE REDESIGN)
async function renderOrdersPage() {
    try {
        const orders = await apiFetch('/orders/');
        state.orders = orders;
        const container = document.getElementById('ordersListContainer');
        if (!container) return;
        
        if (!orders || orders.length === 0) {
            container.innerHTML = `<div style="text-align:center; padding: 60px; color: var(--text-muted); font-size:1.1rem;">You have no placed orders yet.</div>`;
            return;
        }
        
        const steps = ['Processing', 'Packed', 'Shipped', 'Out for Delivery', 'Delivered'];
        
        container.innerHTML = orders.map(ord => {
            const currentStepIdx = Math.max(0, steps.indexOf(ord.delivery_status));
            const activePercent = (currentStepIdx / (steps.length - 1)) * 100;
            
            return `
                <div class="order-card">
                    <div class="order-header-flex">
                        <div class="order-id-badge">
                            <div class="order-icon-box"><i class="fas fa-box-open"></i></div>
                            <div>
                                <div class="order-title">Order #${ord.order_id}</div>
                                <div class="order-meta-info">Date: ${ord.order_date} | Payment Method: <strong>${ord.payment_method}</strong></div>
                            </div>
                        </div>
                        <div style="text-align:right;">
                            <div class="price-text" style="font-size:1.4rem;">₹${ord.total_amount.toLocaleString('en-IN')}</div>
                            <span class="status-pill ${ord.payment_status === 'Paid' ? 'status-paid' : 'status-pending'}">
                                <i class="fas ${ord.payment_status === 'Paid' ? 'fa-check-circle' : 'fa-clock'}"></i> ${ord.payment_status}
                            </span>
                        </div>
                    </div>
                    
                    <!-- Interactive Visual Order Delivery Progress Timeline -->
                    <div class="timeline-tracker-wrap">
                        <div class="timeline-tracker">
                            <div class="timeline-bar-bg"></div>
                            <div class="timeline-bar-active" style="width: calc(${activePercent}% * 0.92);"></div>
                            ${steps.map((st, idx) => `
                                <div class="timeline-node ${idx <= currentStepIdx ? 'active' : ''}">
                                    <div class="node-circle">
                                        <i class="fas ${idx <= currentStepIdx ? 'fa-check' : 'fa-circle'}"></i>
                                    </div>
                                    <div class="node-label">${st}</div>
                                </div>
                            `).join('')}
                        </div>
                    </div>
                </div>
            `;
        }).join('');
    } catch (err) {
        console.error('Orders render error:', err);
    }
}

// 6. DASHBOARD PAGE (ATTRACTIVE REDESIGN)
async function renderDashboardPage() {
    try {
        const [customers, categories, products, cartItems, orders] = await Promise.all([
            apiFetch('/customers/'),
            apiFetch('/categories/'),
            apiFetch('/products/'),
            apiFetch('/cart/'),
            apiFetch('/orders/')
        ]);
        
        document.getElementById('statTotalOrders').innerText = orders.length;
        document.getElementById('statActiveOrders').innerText = orders.filter(o => o.delivery_status !== 'Delivered' && o.delivery_status !== 'Cancelled').length;
        document.getElementById('statDeliveredOrders').innerText = orders.filter(o => o.delivery_status === 'Delivered').length;
        
        renderAdminCustomers(customers);
        renderAdminCategories(categories);
        renderAdminProducts(products);
        renderAdminOrders(orders);
    } catch (err) {
        console.error('Dashboard load error:', err);
    }
}

function switchAdminTab(tabId) {
    document.querySelectorAll('.nav-pill').forEach(b => b.classList.remove('active'));
    document.querySelectorAll('.tab-content').forEach(c => c.style.display = 'none');
    
    document.getElementById(`tabBtn_${tabId}`).classList.add('active');
    document.getElementById(`tab_${tabId}`).style.display = 'block';
}

function renderAdminCustomers(list) {
    const tbody = document.getElementById('adminCustomersTable');
    if (!tbody) return;
    tbody.innerHTML = list.map(c => `
        <tr>
            <td><strong>#${c.customer_id}</strong></td>
            <td><strong style="color:var(--text-primary);">${c.full_name}</strong></td>
            <td>${c.email}</td>
            <td>${c.phone}</td>
            <td>${c.address}</td>
            <td>
                <button class="btn-icon-danger" onclick="deleteCustomer(${c.customer_id})"><i class="fas fa-trash-alt"></i> Delete</button>
            </td>
        </tr>
    `).join('');
}

function renderAdminCategories(list) {
    const tbody = document.getElementById('adminCategoriesTable');
    if (!tbody) return;
    tbody.innerHTML = list.map(cat => `
        <tr>
            <td><strong>#${cat.category_id}</strong></td>
            <td><strong style="color:var(--text-primary);">${cat.category_name}</strong></td>
            <td>${cat.description}</td>
            <td>
                <button class="btn-icon-danger" onclick="deleteCategory(${cat.category_id})"><i class="fas fa-trash-alt"></i> Delete</button>
            </td>
        </tr>
    `).join('');
}

function renderAdminProducts(list) {
    const tbody = document.getElementById('adminProductsTable');
    if (!tbody) return;
    tbody.innerHTML = list.map(p => `
        <tr>
            <td><strong>#${p.product_id}</strong></td>
            <td><strong style="color:var(--text-primary);">${p.product_name}</strong></td>
            <td><span class="status-pill status-paid">${p.category}</span></td>
            <td>${p.brand}</td>
            <td><span class="price-text">₹${p.price.toLocaleString('en-IN')}</span></td>
            <td><strong>${p.stock}</strong> pcs</td>
            <td>
                <button class="btn-icon-danger" onclick="deleteProduct(${p.product_id})"><i class="fas fa-trash-alt"></i> Delete</button>
            </td>
        </tr>
    `).join('');
}

function renderAdminOrders(list) {
    const tbody = document.getElementById('adminOrdersTable');
    if (!tbody) return;
    const statuses = ['Processing', 'Packed', 'Shipped', 'Out for Delivery', 'Delivered', 'Cancelled'];
    tbody.innerHTML = list.map(o => `
        <tr>
            <td><strong>#${o.order_id}</strong></td>
            <td><strong style="color:var(--text-primary);">${o.customer_name}</strong></td>
            <td><span class="price-text">₹${o.total_amount.toLocaleString('en-IN')}</span></td>
            <td>${o.payment_method} (${o.payment_status})</td>
            <td>
                <select onchange="updateOrderStatus(${o.order_id}, this.value)" style="padding: 6px 12px; font-weight:700; border-radius:10px;">
                    ${statuses.map(s => `<option value="${s}" ${o.delivery_status === s ? 'selected' : ''}>${s}</option>`).join('')}
                </select>
            </td>
            <td>
                <button class="btn-icon-danger" onclick="deleteOrder(${o.order_id})"><i class="fas fa-trash-alt"></i> Delete</button>
            </td>
        </tr>
    `).join('');
}

async function deleteCustomer(id) {
    if (confirm(`Are you sure you want to delete customer #${id}?`)) {
        await apiFetch(`/customers/delete/${id}/`, 'DELETE');
        showToast('Customer record deleted', 'info');
        renderDashboardPage();
    }
}

async function deleteCategory(id) {
    if (confirm(`Are you sure you want to delete category #${id}?`)) {
        await apiFetch(`/categories/delete/${id}/`, 'DELETE');
        showToast('Category record deleted', 'info');
        renderDashboardPage();
    }
}

async function deleteProduct(id) {
    if (confirm(`Are you sure you want to delete product #${id}?`)) {
        await apiFetch(`/products/delete/${id}/`, 'DELETE');
        showToast('Product item deleted', 'info');
        renderDashboardPage();
    }
}

async function deleteOrder(id) {
    if (confirm(`Are you sure you want to delete order #${id}?`)) {
        await apiFetch(`/orders/delete/${id}/`, 'DELETE');
        showToast('Order record deleted', 'info');
        renderDashboardPage();
    }
}

async function updateOrderStatus(orderId, newStatus) {
    try {
        await apiFetch(`/orders/update/${orderId}/`, 'PUT', { delivery_status: newStatus });
        showToast(`Order #${orderId} status updated to ${newStatus}`, 'success');
    } catch (e) {
        showToast('Failed to update status', 'error');
    }
}

async function handleAddProductFormSubmit(event) {
    event.preventDefault();
    const form = event.target;
    const newProduct = {
        product_id: parseInt(form.product_id.value) || (300 + Date.now() % 1000),
        product_name: form.product_name.value,
        category: form.category.value,
        brand: form.brand.value,
        price: parseFloat(form.price.value),
        stock: parseInt(form.stock.value),
        image_url: form.image_url.value || 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?auto=format&fit=crop&w=600&q=80',
        description: form.description.value
    };
    try {
        await apiFetch('/products/add/', 'POST', newProduct);
        showToast('Product item added successfully!', 'success');
        form.reset();
        document.getElementById('addProductModal').classList.remove('show');
        renderDashboardPage();
    } catch (e) {
        showToast('Error adding product', 'error');
    }
}
