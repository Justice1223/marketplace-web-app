<script>
  import backgroundImg from "$lib/images/home-bg.png";
  import QuickSearch from "$lib/partials/QuickSearch.svelte";
</script>


<div>
  <div class="background-image-home" style="background: url({backgroundImg}); background-size: cover;">
  </div>
  <QuickSearch />
</div>

<style>
    .background-image-home {
        width: 100%;
        height: 30em;
        box-shadow: inset 10em 0 20em black, inset -10em 0 20em black;
    }
</style>
