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
  let selectedCategory = $state("");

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
    if (selectedCategory?.length) params.append('c', selectedCategory);
    const queryString = params.toString();
    const url = queryString ? `/search?${queryString}` : '/search';
    window.location.href = url;
  }

  function handleCategoryChange(event) {
    selectedCategory = event.target.value;
    handleSearch();
  }

  function handleInputKeydown(event) {
    if (event.key === 'Enter') handleSearch();
  }

  function toggleView(mode) {
    viewMode = mode;
  }

</script>

<div class="search-results-container">
  <!-- Top search and category bar -->
  <div class="search-bar-row">
    <input
      type="text"
      placeholder="Search..."
      bind:value={searchQuery}
      onkeydown={handleInputKeydown}
      class="search-input"
    />
    <select bind:value={selectedCategory} onchange={handleCategoryChange} class="category-dropdown">
      <option value="">All Categories</option>
      {#each categories.categories as category}
        <option value={category.category_id}>{category.category_name}</option>
      {/each}
    </select>
    <button class="search-btn" onclick={handleSearch}>
      <MaterialSymbol name="search" />
    </button>
  </div>

  <!-- Results Content -->
  <div class="results-content no-sidebar">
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
        <p class="results-count">{results.count} Results</p>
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
  .search-bar-row {
    display: flex;
    justify-content: flex-end;
    align-items: center;
    gap: 1em;
    margin-bottom: 1.5em;
    margin-top: 0.5em;
  }
  .search-input {
    padding: 0.7em 1em;
    font-size: 1em;
    border: 1px solid #ccc;
    border-radius: 4px;
    min-width: 300px;
  }
  .category-dropdown {
    padding: 0.7em 1em;
    font-size: 1em;
    border: 1px solid #ccc;
    border-radius: 4px;
    min-width: 180px;
  }
  .search-btn {
    background: goldenrod;
    color: white;
    border: none;
    border-radius: 4px;
    padding: 0.7em 1.2em;
    font-size: 1em;
    cursor: pointer;
    display: flex;
    align-items: center;
    gap: 0.3em;
  }
  .results-content.no-sidebar {
    display: flex;
    gap: 2rem;
    width: 100%;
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
    justify-content: flex-end;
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
    .results-content.no-sidebar {
      flex-direction: column;
    }
    .results-grid {
      grid-template-columns: 1fr;
    }
    .search-bar-row {
      flex-direction: column;
      align-items: stretch;
      gap: 0.5em;
    }
  }
</style>
