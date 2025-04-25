<script>
    import CategoryIcon from "$lib/components/CategoryIcon.svelte";
</script>

<div class="category-overview-container">
    <h2>Or, search by <span class="goldenrod">Category</span></h2>
    <div class="categories">
        <CategoryIcon name="Electronics" symbol="memory"/>
        <CategoryIcon name="Books" symbol="menu_book"/>
        <CategoryIcon name="Furniture" symbol="chair"/>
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