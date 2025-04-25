<script>
  import {origin} from "$lib/origin.js"
  let props = $props();

  let search = $state("");
  let searchCategory = $state("");
  /**
   * @type {any[]}
   */
  let results = $state([]);
  let resultsCount = $state(0);

  async function searchItems() {
    let res = null;
    if (searchCategory !== "") {
      res = await fetch(`${origin}/api/search?q=${search}&c=${searchCategory}`);
    } else {
      res = await fetch(`${origin}/api/search?q=${search}`);
    }

    if (!res.ok) return;
    
    const resObj = await res.json();

    results = resObj["results"];
    resultsCount = resObj["count"];
  }
</script>
  
  <!-- Header -->
  <header class="header">
    <a href="/" class="home-icon">🏠</a>
    <input type="text" onsubmit={searchItems} bind:value={search} placeholder="Search..." />
    <button class="search-btn" onclick={searchItems}>🔍</button>
    <div class="auth-buttons">
      <a href="login">Login</a>
      <a href="register">Register</a>
    </div>
  </header>
  
  <!-- Main Layout -->
  <div class="layout">
    <!-- Sidebar -->
    <aside class="sidebar">
      <h2>Filters</h2>
      <h3>Categories</h3>
        <select bind:value={searchCategory} >
          <option value="">-- Select a Category --</option>
          {#each props.data.categories as category}
            <option value="{category}">{category}</option>
          {/each}
        </select>
      <h3>Pricing</h3>
      <input type="range" min="0" max="500" />
    </aside>
  
    <!-- Results Grid -->
    <section class="results">
      <h2>Results: {resultsCount}</h2>
      <div class="grid">
        {#each results as result}
          <div class="item">
            <img src="https://ralgazi.com/images/{result.prod_images}" alt="Item" />
            <h4>{result.prod_name}</h4>
            <h6>Category: {result.category_name}</h6>
            <p>{result.details_text}</p>
          </div>
        {/each}
      </div>
    </section>
  </div>
  
  <style>
    .header {
      display: flex;
      align-items: center;
      padding: 1rem;
      gap: 1rem;
      background: #f5f5f5;
      border-bottom: 1px solid #ccc;
    }
  
    .home-icon {
      font-size: 1.5rem;
      text-decoration: none;
    }
  
    .header input {
      flex: 1;
      padding: 0.5rem;
    }
  
    .search-btn {
      padding: 0.5rem 1rem;
    }
  
    .auth-buttons a {
      margin-left: 1rem;
      text-decoration: none;
      color: #007BFF;
    }
  
    .layout {
      display: flex;
      margin-top: 1rem;
    }
  
    .sidebar {
      width: 250px;
      padding: 1rem;
      background: #fafafa;
      border-right: 1px solid #ddd;
    }
  
    .sidebar select, .sidebar input[type="range"] {
      width: 100%;
      margin: 0.5rem 0;
    }
  
    .results {
      flex: 1;
      padding: 1rem;
    }
  
    .grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(150px, 1fr));
      gap: 1rem;
    }
  
    .item {
      background: #eee;
      padding: 1rem;
      text-align: center;
    }
  
    .item img {
      width: 100%;
      height: auto;
    }
  </style>
  