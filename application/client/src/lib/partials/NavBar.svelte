<script>
    import { onMount } from "svelte";
    import MaterialSymbol from "$lib/components/MaterialSymbol.svelte";
    import logo from "$lib/images/logo.png"
    import PersistentInput from "$lib/components/PersistentInput.svelte";
    import Dropdown from "$lib/components/Dropdown.svelte"; 
    import { goto } from "$app/navigation";
    import { getCategories, whoami } from "$lib/requests";

    import Cookies from 'js-cookie'
    let loginButton = $state();
    let dropdown = $state();

    let searchQuery = $state("");
    let categories = $state({ categories: [] });
    let selectedCategory = $state(-1);

    let user = $state({user_details: null});

    $inspect(user);
    onMount(async () => {
      const csrfToken = Cookies.get("csrf_access_token");
      categories = await getCategories();
      user = await whoami(csrfToken);
    });

    async function handleSearch() {
      let params = [];
      if (searchQuery.length > 0) params.push(`q=${encodeURIComponent(searchQuery)}`);
      if (selectedCategory > 0) params.push(`c=${encodeURIComponent(selectedCategory)}`);
      const queryString = params.length ? `?${params.join("&")}` : "";
      await goto(`/search${queryString}`, { invalidateAll: true, replaceState: true });
      if (window.location.pathname === "/search") {
        location.reload();
      }
    }
</script>

<nav>
  <ul>
    <li class="nav-left">
      <div class="home-icon">
        <a href="/">
            <img src={logo} alt="Gator Exchange">
        </a>
      </div>
      <div class="nav-search-area">
        <PersistentInput bind:value={searchQuery} storageKey="search-input" placeholder="Search Gator Exchange..." length={60} verticalPadding=0.8em horizontalPadding=0.4em />
        <select bind:value={selectedCategory} class="category-dropdown">
          <option value={-1}>All Categories</option>
          {#each categories.categories as category}
            <!-- category is always an object with category_id and category_name -->
            <option value={category.category_id}>{category.category_name}</option>
          {/each}
        </select>
        <button class="button-golden search-button" onclick={handleSearch}>
            <MaterialSymbol name="search" />
        </button>
      </div>
    </li>
    <li>
        <a href="/about">About</a>
    </li>
    <li>
      {#if user.user_details === null}
      <a bind:this={loginButton} href="/login" class="button-navbar button-transparent" >Login</a>
      {:else}
       <a bind:this={loginButton} href={`/dashboard/${user.user_details.user_id}`} class="button-navbar button-transparent" >Dashboard</a>
      {/if}
        <a href="/listing/create" class="button-navbar button-golden">
          <MaterialSymbol name="add_circle" />Create Listing</a>
    </li>
  </ul>
</nav>

<style>
  .nav-left {
    display: flex;
    flex-direction: row;
    justify-content: space-between;
    min-width: 75%;
    height: 100%;
  }

  .category-dropdown {
    padding: 0.7em 1em;
    font-size: 1em;
    border: 1px solid #ccc;
    border-radius: 4px;
    min-width: 180px;
    margin-left: 0.5em;
  }

  .button-navbar {
    padding: 0 1.5em;
    min-height: 2.8em;
    font-size: 12pt;
    display: flex;
    flex-direction: row;
    justify-content: center;
    align-items: center;
    text-align: center;
  }

  .button-transparent {
    background-color: transparent;
    border: 0.1em solid lightgray;
    color: white
  }

  .button-golden {
    background-color: #fc3;
    border: 0;
    color: black;
  }

  .home-icon {
    height: 100%;
    display: flex;
    flex-direction: column;
    justify-content: center;
    padding: 0 2em 0 0.4em;
  }

  .home-icon img {
    height: 100%;
    max-height: 5em;
  }

  a {
    text-decoration: none;
    color: white;
  }

  ul {
    display: flex;
    flex-direction: row;
    justify-content: space-between;
    height: 6em;
    padding: 0;
    padding-right: 2.5em;
    margin: 0;
    width: 100%;
    align-items: center;
  }
  ul > li {
    list-style: none;
    display: flex;
    flex-direction: row;
    gap: 0.3em;
  }

  .nav-search-area {
    align-items: center;
    display: flex;
    flex-direction: row;
    gap: 0.3em;
    flex: 1;
    max-width: 600px;
  }

  .search-button {
    padding: 0.8em 1em;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 4px;
    cursor: pointer;
    transition: background-color 0.2s ease;
  }

  .search-button:hover {
    background-color: goldenrod;
  }

  nav {
    background-color: #231161;
    border-bottom: 0.3em solid #140a38;
    align-items: center;
    display:flex;
  }

  @media (max-width: 768px) {
    .nav-left {
      min-width: auto;
      flex-direction: column;
      gap: 1em;
      padding: 1em 0;
    }

    .home-icon {
      padding: 0;
      align-items: center;
    }

    .home-icon img {
      max-height: 3em;
    }

    .nav-search-area {
      max-width: 100%;
      padding: 0 1em;
    }

    ul {
      flex-direction: column;
      height: auto;
      padding: 0;
      align-items: stretch;
    }

    ul > li {
      flex-direction: column;
      align-items: center;
      gap: 1em;
      padding: 0 1em;
    }

    .button-navbar {
      width: 100%;
      margin: 0 0;
      padding: 0;
    }

    .search-button {
      width: 100%;
    }
    .category-dropdown {
      width: 100%;
      margin-left: 0;
      margin-top: 0.5em;
    }
  }
</style>
