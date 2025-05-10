<script>
  import backgroundImg from "$lib/images/home-bg.jpg";
  import QuickSearch from "$lib/partials/QuickSearch.svelte";
  import PopularCategories from "$lib/partials/PopularCategories.svelte";
  import FeaturedListings from "$lib/partials/FeaturedListings.svelte";
  import CategoryOverview from "$lib/partials/CategoryOverview.svelte";
  import ListingIcon from "$lib/components/ListingIcon.svelte";

  console.log(import.meta.env);
</script>

<div>
  <div
    class="background-image-home"
    style="background: url({backgroundImg}); background-size: cover;"
  >
    <div class="background-container">
      <div class="header-text-container">
        <h1><span class="goldenrod">Gator</span> Exchange</h1>
        <h4><i>SFSU buy and sell made easy</i></h4>
      </div>
      <PopularCategories />
    </div>
  </div>
  <!-- <QuickSearch /> -->
  <div class="recent-listings-container">
    <h2>Recent Listings</h2>
    <div class="recent-items-container">
      <ListingIcon id={101} />
      <ListingIcon id={102} />
      <ListingIcon id={103} />
    </div>
  </div>
  <FeaturedListings />
  <CategoryOverview />
</div>

<style>
  .background-image-home {
    width: 100%;
    height: 30em;
    box-shadow:
      inset 10em 0 20em black,
      inset -10em 0 20em black;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
  }

  .background-container {
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    height: 20em;
    margin-top: 5.5em;
    margin-bottom: 8.5em;
  }

  .header-text-container {
    display: flex;
    flex-direction: column;
    align-items: center;
  }

  h1 {
    font-size: 5em;
    font-weight: 600;
    margin: 0;
    color: white;
  }


  h4 {
    font-size: 1.6em;
    font-weight: 350;
    margin: 0;
    color: white;
  }


  * {
    font-family: "Lato", "Helvetica Neue", Helvetica, Arial, sans-serif;

    /** VARIABLES */
    --color-darkblue-1: #140a38;
  }

  .goldenrod {
    color: goldenrod;
  }

  .recent-listings-container {
    display: flex;
    flex-direction: column;
    align-items: center;
    margin: 2em 8em 0 8em;
  }
  .recent-listings-container h2 {
    margin-bottom: 0.5em;
  }
  .recent-items-container {
    width: 100%;
    min-height: 10em;
    display: flex;
    flex-direction: row;
    justify-content: space-evenly;
    margin-bottom: 2em;
    gap: 2em;
  }
  @media (max-width: 768px) {
    .recent-listings-container {
      margin: 2em 2em 0 2em;
    }
    .recent-items-container {
      flex-wrap: wrap;
      gap: 2em;
    }
  }
  @media (max-width: 480px) {
    .recent-listings-container {
      margin: 1em 1em 0 1em;
    }
    .recent-items-container {
      flex-direction: column;
      align-items: center;
      gap: 1.5em;
    }
  }
</style>
