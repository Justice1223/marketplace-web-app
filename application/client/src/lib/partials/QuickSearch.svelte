<script>
  import { goto } from "$app/navigation";
  import { getCategories } from "$lib/requests";
  import { onMount } from "svelte";


  let categories = $state({});
  let searchText = $state("");

  let selectedCategory = $state("");

  onMount(async () => {
    categories = await getCategories();
  });

  async function makeSearch() {
    let params = new URLSearchParams();
    
    if (searchText.length !== 0) {
      params.append('q', searchText);
    }
    if (selectedCategory.length !== 0) {
      params.append('c', selectedCategory);
    }

    const queryString = params.toString();
    const url = queryString ? `/search?${queryString}` : '/search';
    
    await goto(url);
  }
</script>

<div class="centered-container">
  <div class="search-container">
    <div class="search-form">
      <input bind:value={searchText} type="text" size="50" placeholder="Find what you need..."/>
      <select bind:value={selectedCategory}>
        <option value="">Choose A Category...</option>
        {#each categories.categories as category}
          <option value={category.category_id}>{category.category_name}</option>
        {/each}
      </select>
      <button onclick={makeSearch}>
        Search Now
      </button>
    </div>
  </div>
</div>

<style>
  .search-container {
    min-height: 10em;
    background-color: white;
    box-shadow: -1px 3px 6px rgba(0, 0, 0, 0.12);
    border-radius: 0.4em;
    padding: 0 2em;
    display: flex;
    flex-direction: column;
    justify-content: center;
  }
  .centered-container {
    width: 100%;
    display: flex;
    flex-direction: row;
    justify-content: center;
    transform: translateY(-5em);
  }

  input[type="text"] {
    font-size: 11pt;
    padding: 0.8em 0.4em;
    color: gray;
  }

  button{
    padding: 0 2em;
    background-color: goldenrod;
    color: white;
    border: none;
    font-size: 16pt;
  }

  select {
    font-size: 11pt;
    color: gray;
    padding-right: 10em;
  }

  .search-form {
    width: 100%;
    display: flex;
    flex-direction: row;
    justify-content: center;
    gap: 0.2em;
  }

  form input {
    border: 0.1em solid darkgray;
  }

  * {
    color: black;
  }

  @media (max-width: 768px) {
    .centered-container {
      padding: 0;
    }

    .search-container {
      padding: 0 1em;
    }

    form {
      flex-direction: column;
      gap: 0.5em;
    }

    input[type="text"],
    select,
    input[type="submit"] {
      width: 100%;
      padding: 0.6em;
    }

    select {
      padding-right: 0.6em;
    }

    input[type="submit"] {
      font-size: 14pt;
    }
  }

  @media (max-width: 480px) {
    .centered-container {
      transform: translateY(-3em);
    }

    .search-container {
      min-height: 8em;
    }

    input[type="text"],
    select,
    input[type="submit"] {
      font-size: 10pt;
      padding: 0.5em;
    }

    input[type="submit"] {
      font-size: 12pt;
    }
  }
</style>
