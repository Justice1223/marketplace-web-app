<script>
    import MaterialSymbol from "$lib/components/MaterialSymbol.svelte";
</script>

<div class="popular-categories-container">
  <h3>FEATURED CATEGORIES</h3>
  <div class="categories-container">
    <button><MaterialSymbol --color="lightgray" name="menu_book"/>Books</button>
    <button><MaterialSymbol --color="lightgray" name="memory"/>Electronics</button>
    <button><MaterialSymbol --color="lightgray" name="chair"/>Furniture</button>
  </div>
</div>


<style>
    .popular-categories-container {
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        min-width: 35%;
    }

    h3 {
        color: white;
    }

    .categories-container {
        display: flex;
        flex-direction: row;
        gap: 0.4em;
    }
    
    h3 {
        padding-bottom: 0.6em;
    }

    button {
        background-color: transparent;
        border: 0.1em solid lightgray;
        padding: 0.2em 0.4em;
        color: lightgray;
        display: flex;
        flex-direction: row;
        align-items: center;
        gap: 0.3em;
    }
    
</style>