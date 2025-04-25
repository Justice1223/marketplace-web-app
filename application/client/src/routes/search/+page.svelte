# Search Results Page
<script>
    import { onMount } from 'svelte';
    import ListingIcon from '$lib/components/ListingIcon.svelte';

    // Search parameters
    let searchQuery = '';
    let selectedCategory = '';
    let selectedLocation = '';
    let sortBy = 'Most Recent';
    let viewMode = 'grid'; // 'grid' or 'list'

    // Categories with counts
    const categories = [
        { name: 'All Category', count: 0 },
        { name: 'Laptops', count: 93 },
        { name: 'Iphone', count: 233 },
        { name: 'Microsoft', count: 183 },
        { name: 'Monitors', count: 343 }
    ];

    // Locations with counts
    const locations = [
        { name: 'Nearby', count: 0 },
        { name: 'New York', count: 93 },
        { name: 'New Jersey', count: 233 },
        { name: 'Florida', count: 183 },
        { name: 'California', count: 130 },
        { name: 'Texas', count: 40 },
        { name: 'Alaska', count: 81 }
    ];

    // Mock search results
    const searchResults = [
        {
            id: 1,
            name: '11inch Macbook Air',
            category: 'Electronics',
            date: '26th December',
            description: 'Lorem ipsum dolor sit amet, consectetur adipiscing elit. Explicabo, aliquam!',
            rating: 4
        },
        {
            id: 2,
            name: 'Study Table Combo',
            category: 'Furniture',
            date: '26th December',
            description: 'Lorem ipsum dolor sit amet, consectetur adipiscing elit. Explicabo, aliquam!',
            rating: 4
        },
        {
            id: 3,
            name: '11inch Macbook Air',
            category: 'Electronics',
            date: '26th December',
            description: 'Lorem ipsum dolor sit amet, consectetur adipiscing elit. Explicabo, aliquam!',
            rating: 4
        }
    ];

    // Price range
    let priceRange = '$10 - $5000';

    // Condition filters
    const conditions = [
        'Brand New',
        'Almost New',
        'Gently New',
        'Barely New'
    ];
    let selectedConditions = [];

    function toggleView(mode) {
        viewMode = mode;
    }

    function handleSort(event) {
        sortBy = event.target.value;
    }
</script>

<div class="search-results-container">
    <!-- Search Header -->
    <div class="search-header">
        <div class="search-bar">
            <input type="text" placeholder="What are you looking for" bind:value={searchQuery}>
            <select bind:value={selectedCategory}>
                <option value="">Category</option>
                {#each categories as category}
                    <option value={category.name}>{category.name}</option>
                {/each}
            </select>
            <input type="text" placeholder="Location" bind:value={selectedLocation}>
            <button class="search-button">Search Now</button>
        </div>
    </div>

    <!-- Results Content -->
    <div class="results-content">
        <!-- Sidebar -->
        <aside class="sidebar">
            <!-- Categories -->
            <section class="filter-section">
                <h3>Categories</h3>
                <ul>
                    {#each categories as category}
                        <li>
                            <a href="#{category.name.toLowerCase()}" class="filter-link">
                                {category.name}
                                <span class="count">({category.count})</span>
                            </a>
                        </li>
                    {/each}
                </ul>
            </section>

            <!-- Locations -->
            <section class="filter-section">
                <h3>Locations</h3>
                <ul>
                    {#each locations as location}
                        <li>
                            <a href="#{location.name.toLowerCase()}" class="filter-link">
                                {location.name}
                                <span class="count">({location.count})</span>
                            </a>
                        </li>
                    {/each}
                </ul>
            </section>

            <!-- Show Products -->
            <section class="filter-section">
                <h3>Show Products</h3>
                <select class="filter-select">
                    <option>Popularity</option>
                    <option>Newest First</option>
                    <option>Price: Low to High</option>
                    <option>Price: High to Low</option>
                </select>
            </section>

            <!-- Price Range -->
            <section class="filter-section">
                <h3>Price Range</h3>
                <input type="text" class="price-range" bind:value={priceRange}>
            </section>

            <!-- Condition -->
            <section class="filter-section">
                <h3>By Condition</h3>
                {#each conditions as condition}
                    <label class="condition-checkbox">
                        <input 
                            type="checkbox" 
                            value={condition}
                            bind:group={selectedConditions}
                        >
                        {condition}
                    </label>
                {/each}
            </section>
        </aside>

        <!-- Results Area -->
        <main class="results-area">
            <!-- Results Header -->
            <div class="results-header">
                <h2>Results For "Electronics"</h2>
                <p class="results-count">123 Results on 12 December, 2017</p>
                
                <div class="results-controls">
                    <div class="sort-controls">
                        <span>Short</span>
                        <select bind:value={sortBy} on:change={handleSort}>
                            <option>Most Recent</option>
                            <option>Price: Low to High</option>
                            <option>Price: High to Low</option>
                            <option>Most Popular</option>
                        </select>
                    </div>
                    
                    <div class="view-controls">
                        <span>Views</span>
                        <button 
                            class="view-button {viewMode === 'grid' ? 'active' : ''}"
                            on:click={() => toggleView('grid')}
                        >
                            □
                        </button>
                        <button 
                            class="view-button {viewMode === 'list' ? 'active' : ''}"
                            on:click={() => toggleView('list')}
                        >
                            ☰
                        </button>
                    </div>
                </div>
            </div>

            <!-- Results Grid -->
            <div class="results-grid" class:list-view={viewMode === 'list'}>
                {#each searchResults as result}
                    <div class="result-card">
                        <ListingIcon name={result.name} />
                    </div>
                {/each}
            </div>

            <!-- Pagination -->
            <div class="pagination">
                <a href="#prev">«</a>
                <a href="#1">1</a>
                <a href="#2" class="active">2</a>
                <a href="#3">3</a>
                <a href="#next">»</a>
            </div>
        </main>
    </div>
</div>

<style>
    .search-results-container {
        max-width: 1200px;
        margin: 0 auto;
        padding: 1rem;
    }

    .search-header {
        background: #4A1B7F;
        margin: -1rem -1rem 2rem -1rem;
        padding: 1rem;
    }

    .search-bar {
        display: flex;
        gap: 1rem;
        max-width: 1200px;
        margin: 0 auto;
    }

    .search-bar input,
    .search-bar select {
        padding: 0.75rem;
        border: none;
        border-radius: 4px;
        font-size: 1rem;
    }

    .search-bar input:first-child {
        flex: 2;
    }

    .search-bar select,
    .search-bar input:last-of-type {
        flex: 1;
    }

    .search-button {
        background: #2E0F4D;
        color: white;
        border: none;
        padding: 0.75rem 1.5rem;
        border-radius: 4px;
        cursor: pointer;
        font-weight: 500;
    }

    .search-button:hover {
        background: #1A082E;
    }

    .results-content {
        display: flex;
        gap: 2rem;
    }

    .sidebar {
        flex: 0 0 250px;
    }

    .filter-section {
        margin-bottom: 2rem;
    }

    .filter-section h3 {
        color: #333;
        margin-bottom: 1rem;
        font-size: 1.1rem;
    }

    .filter-section ul {
        list-style: none;
        padding: 0;
        margin: 0;
    }

    .filter-link {
        display: flex;
        justify-content: space-between;
        padding: 0.5rem 0;
        color: #666;
        text-decoration: none;
    }

    .filter-link:hover {
        color: #4A1B7F;
    }

    .count {
        color: #999;
    }

    .filter-select,
    .price-range {
        width: 100%;
        padding: 0.5rem;
        border: 1px solid #ddd;
        border-radius: 4px;
    }

    .condition-checkbox {
        display: block;
        margin: 0.5rem 0;
        color: #666;
    }

    .results-area {
        flex: 1;
    }

    .results-header {
        margin-bottom: 2rem;
    }

    .results-header h2 {
        color: #333;
        margin: 0;
    }

    .results-count {
        color: #666;
        margin: 0.5rem 0 1rem 0;
    }

    .results-controls {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 1rem 0;
        border-bottom: 1px solid #eee;
    }

    .sort-controls,
    .view-controls {
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }

    .view-button {
        background: none;
        border: 1px solid #ddd;
        padding: 0.5rem;
        cursor: pointer;
        color: #666;
    }

    .view-button.active {
        background: #4A1B7F;
        color: white;
        border-color: #4A1B7F;
    }

    .results-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 1.5rem;
        margin-bottom: 2rem;
        justify-items: center;
    }

    .results-grid.list-view {
        grid-template-columns: 1fr;
    }

    .result-card {
        width: 100%;
        display: flex;
        justify-content: center;
    }

    .pagination {
        display: flex;
        justify-content: center;
        gap: 0.5rem;
    }

    .pagination a {
        color: #666;
        text-decoration: none;
        padding: 0.5rem 1rem;
        border: 1px solid #ddd;
        border-radius: 4px;
    }

    .pagination a.active {
        background: #4A1B7F;
        color: white;
        border-color: #4A1B7F;
    }

    @media (max-width: 1024px) {
        .results-grid {
            grid-template-columns: repeat(2, 1fr);
        }
    }

    @media (max-width: 768px) {
        .results-content {
            flex-direction: column;
        }

        .sidebar {
            flex: none;
            width: 100%;
        }

        .search-bar {
            flex-direction: column;
        }

        .results-grid {
            grid-template-columns: 1fr;
        }
    }
</style> 