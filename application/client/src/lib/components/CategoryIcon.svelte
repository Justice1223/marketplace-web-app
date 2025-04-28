<script>
    import MaterialSymbol from "$lib/components/MaterialSymbol.svelte"
    let {name, symbol} = $props();
</script>

<a href="/search" class="category-icon-container">
    <MaterialSymbol name={symbol} />
    <h3>{name}</h3>
    <p>100+ items</p>
</a>

<style>
    .category-icon-container {
        width: 20em;
        background-color: white;
        display: flex;
        flex-direction: column;
        align-items: center;
        padding: 1.6em 0;
        box-shadow: -1px 3px 6px rgba(0, 0, 0, 0.12);
    }

    .category-icon-container:hover {
        transform: scale(1.05);
        transition: transform 0.3s ease;
    }

    h3 {
        color: darkgray;
        margin-top: 0.8em;
    }

    p {
        color: darkgray;
        margin-top: 0.2em;
    }
</style>