<script>
  import placeholder from "$lib/images/placeholder.jpg";
  import MaterialSymbol from "./MaterialSymbol.svelte";
  import { goto } from "$app/navigation";
  import { image_base } from "$lib/origin";
  import { onMount } from "svelte";
  import { getListing } from "$lib/requests.js"
  let { id = -1 } = $props();

  function navigateToProduct() {
    goto(`/listing/${id}`);
  }

  let listingInfo = $state({});

  let imageIcon = $derived(listingInfo.prod_images ? `${image_base}/${listingInfo.prod_images}` : placeholder);
  let category = $derived.by(() => {
    if (!listingInfo.category_name) {
      return {
        name: "none",
        symbol: "help",
        id: -1
      };
    }

    return {
      name: listingInfo.category_name,
      symbol: listingInfo.category_symbol,
      id: listingInfo.category_id
    };
  });

  onMount(async () => {
    if (id !== -1) {
      listingInfo = await getListing(id);
    }
  });
</script>

<div class="listing-icon-container" onclick={navigateToProduct} role="button" tabindex="0" onkeydown={(e) => e.key === 'Enter' && navigateToProduct()}>
  <img src={imageIcon} alt="Placeholder" />
  <h5>{listingInfo.prod_name ?? "unknown"}</h5>
  <ul class="attributes-info-top">
    <li><MaterialSymbol --color="darkgray" name={category.symbol} /><span>{category.name}</span></li>
    <li><span>Price: $ {listingInfo.selling_price ?? "invaluable"}</span></li>
    <li><MaterialSymbol --color="darkgrey" name="star" /><span>Open to Barter</span></li>
  </ul>
  <p>
    {listingInfo.header_text ?? "What is this? Like what?"}
  </p>
</div>

<style>
  .listing-icon-container {
    width: 20em;
    background-color: white;
    display: flex;
    flex-direction: column;
    align-items: center;
    padding: 1.6em 0;
    box-shadow: -1px 3px 6px rgba(0, 0, 0, 0.12);
    cursor: pointer;
    transition: transform 0.2s ease-in-out;
  }

  .listing-icon-container:hover {
    transform: translateY(-5px);
  }

  .listing-icon-container:focus {
    outline: 2px solid #007bff;
    outline-offset: 2px;
  }

  .listing-icon-container:hover {
    transform: scale(1.05);
    transition: transform 0.3s ease;
  }

  .listing-icon-container > img {
    width: 18em;
    border-radius: 2em;
    height: 18em;
  }

  p {
    margin: 1em 0;
    color: darkgray;
    width: 90%;
    padding-left: 1em;
  }

  h5 {
    color: black;
    font-size: 14pt;
    font-weight: 400;
    width: 100%;
    padding-left: 1em;
    margin-top: 0.8em;
  }

  li {
    display: flex;
    flex-direction: row;
    align-items: center;
    gap: 0.3em;
  }

  span {
    color: darkgray;
    font-size: 10pt;
    line-height: 1;
  }

  .attributes-info-top {
    width: 100%;
    padding-left: 1em;
    margin: 0.4em 0;
    display: flex;
    flex-direction: row;
    list-style: none;
    gap: 0.8em;
  }

  .attributes-info-top :global(.material-symbols-outlined) {
    font-size: 16px;
    line-height: 1;
  }
</style>
