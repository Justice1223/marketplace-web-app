<script>
  import { onMount } from "svelte";
  import ListingIcon from "$lib/components/ListingIcon.svelte";
  import { getCategories } from "$lib/requests";
  import MaterialSymbol from "$lib/components/MaterialSymbol.svelte";

  let {data} = $props();

  // Search parameters
  let searchQuery = $state(data.params?.q ?? "");
  let sortBy = $state(data.params?.sort ?? "recent");
  let viewMode = $state("grid"); // 'grid' or 'list'

  // Categories with counts
  let categories = $state({});

  let selectedCategory = $state(-1);

  let results = $state({
    count: data.count,
    results: data.results
  });
  onMount(async () => {
    categories = await getCategories();
  });

  function handleSearch() {
    // Implement search logic here, e.g., update URL with query and category
    let params = new URLSearchParams();
    if (searchQuery?.length) params.append('q', searchQuery);
    if (selectedCategory !== -1) params.append('c', selectedCategory.toString());

    const queryString = params.toString();
    const url = queryString ? `/search?${queryString}` : '/search';
    window.location.href = url;
  }

  // Track selected categories
  /**
   * @type {any[]}
   */
  let selectedCategories = $state([]);

  // Price range
  let priceRange = $state(100);

  /**
   * @param {string} mode
   */
  function toggleView(mode) {
    viewMode = mode;
  }

</script>

  <!-- Top search and category bar -->

<div class="search-results-container">
  <!-- Results Content -->
  <div class="results-content">
    <!-- Sidebar -->
    <aside class="sidebar">
      <div class="filter-section">
        <h3>Sort By</h3>
        <ul>
          <li>
            <label class="filter-link">
              <input type="radio" name="sort" value="recent" bind:group={sortBy} checked>
              <span>Most Recent</span>
            </label>
          </li>
          <li>
            <label class="filter-link">
              <input type="radio" name="sort" value="p_lohi" bind:group={sortBy}>
              <span>Price: Low to High</span>
            </label>
          </li>
          <li>
            <label class="filter-link">
              <input type="radio" name="sort" value="p_hilo" bind:group={sortBy}>
              <span>Price: High to Low</span>
            </label>
          </li>
        </ul>
      </div>
      <!-- Categories -->
      <section class="filter-section">
        <h3>Categories</h3>
        <ul>
          {#each categories.categories as category}
            <li>
              <label class="filter-link">
                <MaterialSymbol name={category.category_symbol} --color="darkgray" />
                <input
                  type="checkbox"
                  value={category.category_name}
                  checked={selectedCategories.includes(category.category_id)}
                  onchange={() => toggleCategory(category.category_id)}
                />
                <span class:selected={selectedCategories.includes(category.category_id)}>{category.category_name}</span>
                <span class="count">(100+)</span>
              </label>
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
          />
          <div class="price-display">${priceRange} or less</div>
        </div>
      </section>
    </aside>

    <!-- results area -->
    <main class="results-area">
      <!-- results header -->
      <div class="results-header">
        <h2>
          {#if searchQuery?.length ?? 0 !== 0}
            results for "{searchQuery}"
          {:else}
            showing all results
          {/if}
        </h2>
        <p class="results-count">{results.count} Results on 23 April, 2025</p>

        <div class="results-controls">
          <div class="view-controls">
            <span>Views</span>
            <button
              class="view-button {viewMode === 'grid' ? 'active' : ''}"
              onclick={() => toggleView("grid")}
            >
              □
            </button>
            <button
              class="view-button {viewMode === 'list' ? 'active' : ''}"
              onclick={() => toggleView("list")}
            >
              ☰
            </button>
          </div>
        </div>
      </div>

      <!-- Results Grid -->
      <div class="results-grid" class:list-view={viewMode === "list"}>
        {#if results.count !== 0}
        {#each results.results as result}
          <div class="result-card">
            <ListingIcon id={result.listing_id} />
          </div>
        {/each}
        {:else}
          <h2>We couldn't find anything...</h2>
        {/if}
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
    border-right: 1px solid #eee;
  }

  .filter-section {
    margin-bottom: 2rem;
  }

  .filter-section h3 {
    color: #333;
    margin-bottom: 1rem;
    font-size: 1.1rem;
  }

  h2 {
    color: darkgray;
    font-weight: 350;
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
    cursor: pointer;
    align-items: center;
    gap: 0.2em;
  }

  .filter-link input[type="radio"] {
    position: absolute;
    opacity: 0;
    width: 0;
    height: 0;
  }

  .filter-link span {
    flex: 1;
  }

  .filter-link input[type="radio"]:checked + span {
    color: #4a1b7f;
  }

  .filter-link:hover {
    color: #4a1b7f;
  }

  .count {
    color: #999;
  }

  .price-range-container {
    width: 100%;
    max-width: 220px;
    box-sizing: border-box;
  }

  .price-slider {
    width: 100%;
    max-width: 100%;
    height: 6px;
    background: #ddd;
    border-radius: 3px;
    outline: none;
    display: block;
    margin: 0 auto;
  }

  .price-slider::-webkit-slider-thumb {
    -webkit-appearance: none;
    width: 20px;
    height: 20px;
    background: #4a1b7f;
    border-radius: 50%;
    cursor: pointer;
    transition: background 0.3s;
  }

  .price-slider::-moz-range-thumb {
    width: 20px;
    height: 20px;
    background: #4a1b7f;
    border-radius: 50%;
    cursor: pointer;
    border: none;
  }

  .price-slider::-webkit-slider-thumb:hover {
    background: #daa520;
  }

  .price-display {
    text-align: center;
    margin-top: 0.5rem;
    color: #4a1b7f;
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
    background: #4a1b7f;
    color: white;
    border-color: #4a1b7f;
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
    background: #4a1b7f;
    color: white;
    border-color: #4a1b7f;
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

  .filter-link input[type="checkbox"] {
    position: absolute;
    opacity: 0;
    width: 0;
    height: 0;
  }

  .filter-link span.selected {
    color: #4a1b7f;
  }
</style>
