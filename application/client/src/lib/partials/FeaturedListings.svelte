<script>
  import ListingIcon from "$lib/components/ListingIcon.svelte";


  import ItemIcon from "$lib/components/ListingIcon.svelte";

</script>


<div class="featured-container">
    <h2>Featured Listings</h2>
    <h4><i>Here's what our users are interested in...</i></h4>
    <hr>

    <div class="featured-items-container">
        <ListingIcon name="Macbook Computer" id={5}/>
        <ListingIcon name="Fancy Chair" id={6} />
        <ListingIcon name="Calculus III Early Transcendentals" id={25}/>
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

    @media (max-width: 768px) {
        .featured-container {
            margin: 0 2em;
        }

        .featured-items-container {
            flex-wrap: wrap;
            gap: 2em;
            margin-top: 2em;
        }

        h2 {
            font-size: 1.5em;
        }

        h4 {
            font-size: 0.9em;
        }

        hr {
            width: 60%;
        }
    }

    @media (max-width: 480px) {
        .featured-container {
            margin: 0 1em;
        }

        .featured-items-container {
            flex-direction: column;
            align-items: center;
            gap: 1.5em;
        }

        h2 {
            font-size: 1.3em;
        }

        h4 {
            font-size: 0.8em;
        }

        hr {
            width: 80%;
        }
    }
</style>