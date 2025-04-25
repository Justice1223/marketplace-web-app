<script>
  import backgroundImg from "$lib/images/home-bg.png";
  import QuickSearch from "$lib/partials/QuickSearch.svelte";
  import PopularCategories from "$lib/partials/PopularCategories.svelte";
  import FeaturedListings from "$lib/partials/FeaturedListings.svelte";
  import CategoryOverview from "$lib/partials/CategoryOverview.svelte";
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
        <button class="create-listing-btn" on:click={() => window.location.href = '/listing/create'}>
          Create New Listing ➕
        </button>
      </div>
      <PopularCategories />
    </div>
  </div>
  <QuickSearch />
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

  .create-listing-btn {
    margin-top: 1rem;
    padding: 0.75rem 1.5rem;
    font-size: 1.1rem;
    background-color: #007BFF;
    color: white;
    border: none;
    border-radius: 6px;
    cursor: pointer;
    transition: background-color 0.2s;
  }

  .create-listing-btn:hover {
    background-color: #0056b3;
  }

  :global {
    h1 {
      font-size: 5em;
      font-weight: 600;
      margin: 0;
    }

    h2 {
        font-size: 2.4em;
        font-weight: 400;
        color: black;
        margin: 0;
    }

    h3 {
      margin: 0;
    }

    h4 {
      font-size: 1.6em;
      font-weight: 350;
      margin: 0;
    }

    h5 {
        margin: 0;
    }

    * {
      color: white;
      font-family: "Lato", "Helvetica Neue", Helvetica, Arial, sans-serif;

      /** VARIABLES */
      --color-darkblue-1: #140a38;
    }

    .goldenrod {
        color: goldenrod;
    }
  }
</style>
