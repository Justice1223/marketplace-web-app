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


    /**
   * @param {string} mode
   */
    function toggleView(mode) {
        viewMode = mode;
    }

    /**
   * @param {{ target: { value: string; }; }} event
   */
    function handleSort(event) {
        sortBy = event.target.value;
    }
</script>

<div class="search-results-container">
   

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


            <!-- Price Range -->
            <section class="filter-section">
                <h3>Price Range</h3>
                <div class="price-range-container">
                    <input 
                        type="range" 
                        min="0" 
                        max="5000" 
                        class="price-slider"
                        bind:value={priceRange}
                    >
                    <div class="price-display">${priceRange}</div>
                </div>
            </section>
        </aside>

        <!-- Results Area -->
        <main class="results-area">
            <!-- Results Header -->
            <div class="results-header">
                <h2>Results For "Electronics"</h2>
                <p class="results-count">100 Results on 23 April, 2025</p>
                
                <div class="results-controls">
                    <div class="sort-controls">
                        <span>Sort</span>
                        <select bind:value={sortBy}>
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

    .price-range-container {
        width: 100%;
        padding: 1rem 0;
    }

    .price-slider {
        width: 100%;
        height: 6px;
        background: #ddd;
        border-radius: 3px;
        outline: none;
    }

    .price-slider::-webkit-slider-thumb {
        -webkit-appearance: none;
        width: 20px;
        height: 20px;
        background: #4A1B7F;
        border-radius: 50%;
        cursor: pointer;
        transition: background 0.3s;
    }

    .price-slider::-moz-range-thumb {
        width: 20px;
        height: 20px;
        background: #4A1B7F;
        border-radius: 50%;
        cursor: pointer;
        border: none;
    }

    .price-slider::-webkit-slider-thumb:hover {
        background: #DAA520;
    }

    .price-display {
        text-align: center;
        margin-top: 0.5rem;
        color: #4A1B7F;
        font-weight: 500;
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

    .sort-controls * {
        color: black;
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


        .results-grid {
            grid-template-columns: 1fr;
        }
    }
</style> 