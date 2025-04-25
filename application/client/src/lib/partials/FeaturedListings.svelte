<script>
  import ListingIcon from "$lib/components/ListingIcon.svelte";


  import ItemIcon from "$lib/components/ListingIcon.svelte";

</script>


<div class="featured-container">
    <h2>Featured Listings</h2>
    <h4><i>Here's what our users are interested in...</i></h4>
    <hr>

    <div class="featured-items-container">
        <ListingIcon name="Macbook Computer"/>
        <ListingIcon name="Fancy Chair"/>
        <ListingIcon name="Calculus III Early Transcendentals"/>
    </div>
</div>


<style>
    .featured-container {
        display:flex;
        flex-direction: column;
        align-items: center;
        margin: 0 8em;
    }
    .featured-items-container {
        width: 100%;
        min-height: 10em;
        display: flex;
        flex-direction: row;
        justify-content: space-evenly;
        margin-top: 3em;
    }

    h4 > i {
        color: darkgray;
        font-size: 16pt;
        font-weight: 350;
    }

    hr {
        width: 40%;
    }
</style>