<script>
    import MaterialSymbol from "$lib/components/MaterialSymbol.svelte"
    let {name, symbol} = $props();
</script>


<div>
    <MaterialSymbol name={symbol} />
    <h3>{name}</h3>
</div>

<style>
    div {
        background-color: white;
    }

    h3 {
        color: darkgray;
    }
</style>