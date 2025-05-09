<script>
    import CategoryIcon from "$lib/components/CategoryIcon.svelte";
  import { getCategories } from "$lib/requests";
  import { onMount } from "svelte";

    
    let categories = $state({});

    onMount(async () => {
        categories = await getCategories();
    });
</script>

<div class="category-overview-container">
    <h2>Or, search by <span class="goldenrod">Category</span></h2>
    <div class="categories">
        {#each categories.categories as category}
        <CategoryIcon name={category.category_name} symbol={category.category_symbol} />
        {/each}
    </div>
</div>

<style>
    .category-overview-container {
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        padding-top: 5em;
        width: 100%;
    }

    .categories {
        width: 80%;
        display: flex;
        flex-wrap: wrap;
        justify-content: center;
        gap: 2em;
        margin-top: 2em;
        margin-bottom: 2em;
    }

    h2 {
        margin-bottom: 1em;
    }
</style>