<script>
    import MaterialSymbol from "$lib/components/MaterialSymbol.svelte";
  import { getCategories } from "$lib/requests";
  import { onMount } from "svelte";

    let categories = $state({});

    onMount(async () => {
        categories = await getCategories();
    });
</script>

<div class="popular-categories-container">
  <h3>FEATURED CATEGORIES</h3>
  <div class="categories-container">
    {#each categories.categories as category}
    <a href="/search?c={category.category_id}"><MaterialSymbol --color="lightgray" name={category.category_symbol} />{category.category_name}</a>
    {/each}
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

    a {
        background-color: transparent;
        border: 0.1em solid lightgray;
        padding: 0.2em 0.4em;
        color: lightgray;
        display: flex;
        flex-direction: row;
        align-items: center;
        gap: 0.3em;
        text-decoration: none;
    }

    @media (max-width: 768px) {
        .popular-categories-container {
            min-width: 100%;
            padding: 1em;
        }

        .categories-container {
            flex-wrap: wrap;
            justify-content: center;
        }

        a {
            padding: 0.4em 0.8em;
            font-size: 0.9em;
        }
    }

    @media (max-width: 480px) {
        h3 {
            font-size: 1.1em;
        }

        .categories-container {
            gap: 0.3em;
        }

        button {
            padding: 0.3em 0.6em;
            font-size: 0.8em;
        }
    }
</style>
