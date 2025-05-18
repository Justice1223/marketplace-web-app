<script>
    import { goto } from "$app/navigation";
    import {image_base} from "$lib/origin.js"
    import placeholder from "$lib/images/placeholder.jpg";
    import { onMount } from "svelte";
    import { getCategory, getUserPublic, getLocation } from "$lib/requests.js";
    import MaterialSymbol from "$lib/components/MaterialSymbol.svelte";

  const {data} = $props();

  const listing = $derived(data.listing);


  let user = $state({});
  let category = $state({});
  let location = $state({});

  // Image carousel state
  let currentSlide = 0;
  let slides = $derived(
      [`${image_base}/${listing.prod_images}`]
  )

  function nextSlide() {
    currentSlide = (currentSlide + 1) % slides.length;
  }

  function prevSlide() {
    currentSlide = (currentSlide - 1 + slides.length) % slides.length;
  }

  onMount(async () => {
    category = await getCategory(listing.category_id);
    user = await getUserPublic(listing.seller_id);
    location = await getLocation(listing.pickup_loc_id);
  });
</script>

<div class="product-page">
  <div class="container">
    <!-- Product Header -->
    <div class="product-header">
      <h1 class="product-title">{listing.prod_name}</h1>
      <div class="product-meta">
        <ul class="list-inline">
          <li class="fa">Posted By: <a href="/dashboard/{user.user_id}">{user.username}</a></li>
          <li class="fa">Category: <a href="/search?c={category.category_id}" class="category-overview">
                        <MaterialSymbol --color="var(--primary-color)" name={category.category_symbol}  />
                        <span>{category.category_name}</span>
                    </a></li>
          <li class="fa">Location: <span>{location.location_name ?? "unspecified"}</span></li>
        </ul>
      </div>
    </div>

    <!-- Product Content -->
    <div class="product-content">
      <!-- Left Column - Images -->
      <div class="product-images">
        <div class="main-image">
          <img src={slides[currentSlide]} alt={listing.prod_name} />
          <button class="prev" onclick={prevSlide} aria-label="Previous image">❮</button>
          <button class="next" onclick={nextSlide} aria-label="Next image">❯</button>
        </div>
        <div class="thumbnail-strip">
          {#each slides as slide, i}
            <button 
              class="thumbnail-btn"
              class:active={i === currentSlide}
              onclick={() => currentSlide = i}
              onkeydown={(e) => e.key === 'Enter' && (currentSlide = i)}
              aria-label="View image {i + 1}"
            >
              <img src={slide} alt="Thumbnail {i + 1}" />
            </button>
          {/each}
        </div>
      </div>

      <!-- Right Column - Details -->
      <div class="product-details">
        <div class="price-box">
          <h2>${listing.selling_price}</h2>
        </div>

        <div class="seller-info">
          <button class="contact-btn" onclick={() => goto(`/contact/${listing.listing_id}/${user.user_id}`)}>Contact Seller</button>
          <h3>Seller Information</h3>
          <div class="seller-profile">
            <a href="/dashboard" tabindex="0">
              <img src={user.profile_avatar ?? placeholder} alt="Seller Profile" class="seller-avatar" />
            </a>
            <div class="seller-meta">
              <a href="/dashboard" class="seller-name" tabindex="0">{user.username}</a>
              <span class="seller-listings">Total Listings: 12</span>
            </div>
          </div>
          <p>Member Since Jun 27, 2023</p>
          <a href="/search">See all listings</a>
        </div>

        <div class="safety-tips">
          <h3>Safety Tips</h3>
          <ul>
            <li>Meet seller at one of our pre-approved meetup locations</li>
            <li>Check the item before you buy</li>
            <li>Pay only after collecting the item</li>
          </ul>
        </div>
      </div>
    </div>

    <!-- Product Tabs -->
    <div class="product-tabs">
      <div class="tab-content">
        <div class="product-description">
          <h3>Product Description</h3>
          <p>{listing.details_text}</p>
        </div>

        <div class="specifications">
          <h3>Product Specifications</h3>
            {#if listing.prod_attribute}
          <table>
            <tbody>
              {#each Object.entries(listing.prod_attribute) as [key, value]}
                <tr>
                  <td>{key}</td>
                  <td>{value}</td>
                </tr>
              {/each}
            </tbody>
          </table>
            {:else}
                <div class="center">
                    <i class="big-text">No attributes specified...</i>
                </div>
            {/if}
        </div>
        <div class="contact-seller-end">
        </div>
      </div>
    </div>
  </div>
</div>

<style>
  .big-text {
    font-size: 36pt;
    font-weight: 350;
    color: gray;
  }

  .center {
      width: 100%;
      display: flex;
      flex-direction: row;
      justify-content: center;
  }
  .product-page {
    padding: 2rem 0;
    background: #f8f9fa;
  }

  .fa > span, .fa > a {
      color: var(--primary-color);
  }

  .container {
    max-width: 1200px;
    margin: 0 auto;
    padding: 0 1rem;
  }

  .product-header {
    padding-bottom: 1.5rem;
    margin-bottom: 1.5rem;
    text-align: center;
    border-bottom: 1px solid #ddd;
  }

  .product-title {
    font-size: 2.5rem;
    font-weight: 600;
    color: #333;
    margin-bottom: 1rem;
    text-align: center;
    text-transform: capitalize;
  }

  .product-meta {
    color: #666;
  }

  .category-overview {
      display: flex;
      flex-direction: row;
      align-items: center;
  }

  .list-inline {
    list-style: none;
    padding: 0;
    margin: 0;
    display: flex;
    gap: 2rem;
  }

  .list-inline a {
    color: var(--primary-color);
    text-decoration: none;
  }

  .product-content {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 2rem;
    margin-bottom: 2rem;
  }

  .product-images {
    background: white;
    padding: 1rem;
    border-radius: 8px;
  }

  .main-image {
    position: relative;
    margin-bottom: 1rem;
  }

  .main-image img {
    width: 100%;
    height: auto;
    border-radius: 4px;
  }

  .prev, .next {
    position: absolute;
    top: 50%;
    transform: translateY(-50%);
    background: rgba(0,0,0,0.5);
    color: white;
    border: none;
    padding: 1rem;
    cursor: pointer;
  }

  .prev { left: 0; }
  .next { right: 0; }

  .thumbnail-strip {
    display: flex;
    gap: 0.5rem;
    overflow-x: auto;
  }

  .thumbnail-btn {
    padding: 0;
    border: 2px solid transparent;
    background: none;
    cursor: pointer;
  }

  .thumbnail-btn.active {
    border-color: #007bff;
  }

  .thumbnail-btn img {
    width: 80px;
    height: 80px;
    object-fit: cover;
  }

  .product-details {
    background: white;
    padding: 1.5rem;
    border-radius: 8px;
  }

  .price-box {
    text-align: center;
    margin-bottom: 2rem;
  }

  .price-box h2 {
    font-size: 2rem;
    color: var(--color-darkblue-1);
    margin-bottom: 1rem;
  }

  .contact-btn {
    width: 100%;
    padding: 0.75rem;
    margin-bottom: 0.5rem;
    border: none;
    border-radius: 0.1em;
    cursor: pointer;
    font-size: 12pt;
  }

  .contact-btn:hover {
    background: darkgray;
    color: white;
  }

  .offer-btn {
    width: 100%;
    padding: 0.75rem;
    margin-bottom: 0.5rem;
    border: none;
    border-radius: 0.1em;
    cursor: pointer;
    font-size: 12pt;
    background: goldenrod;
    color: white;
  }

  .offer-btn:hover {
    background: gold;
    color: white;
  }

  .seller-info, .safety-tips {
    margin-top: 2rem;
  }

  .safety-tips ul {
    list-style: none;
    padding: 0;
  }

  .safety-tips li {
    margin-bottom: 0.5rem;
    padding-left: 1.5rem;
    position: relative;
  }

  .safety-tips li:before {
    content: "✓";
    position: absolute;
    left: 0;
    color: #28a745;
  }

  .product-tabs {
    background: white;
    border-radius: 8px;
    padding: 1.5rem;
  }

  .specifications table {
    width: 100%;
    border-collapse: collapse;
  }

  .specifications td {
    padding: 0.75rem;
    border-bottom: 1px solid #dee2e6;
  }

  .specifications td:first-child {
    font-weight: bold;
    width: 40%;
  }

  .seller-profile {
    display: flex;
    align-items: center;
    gap: 1rem;
    margin-bottom: 1rem;
  }
  .seller-avatar {
    width: 64px;
    height: 64px;
    border-radius: 50%;
    object-fit: cover;
    cursor: pointer;
    border: 2px solid #eee;
    transition: border 0.2s;
  }
  .seller-avatar:focus, .seller-avatar:hover {
    border: 2px solid #007bff;
  }
  .seller-meta {
    display: flex;
    flex-direction: column;
  }
  .seller-name {
    font-weight: bold;
    color: #333;
    cursor: pointer;
    font-size: 1.1rem;
    margin-bottom: 0.25rem;
    outline: none;
  }
  .seller-name:focus, .seller-name:hover {
    color: #007bff;
    text-decoration: underline;
  }
  .seller-listings {
    color: #888;
    font-size: 0.95rem;
  }

  .fa {
      display: flex;
      flex-direction: row;
      align-items: center;
      gap: 0.3em;
  }

  @media (max-width: 768px) {
    .product-content {
      grid-template-columns: 1fr;
    }

    .product-header {
      padding: 1rem;
    }

    .product-title {
      font-size: 1.8rem;
    }

    .list-inline {
      flex-direction: column;
      gap: 0.5rem;
      align-items: center;
    }

    .main-image img {
      max-height: 300px;
      object-fit: contain;
    }

    .thumbnail-strip {
      justify-content: center;
    }

    .thumbnail-btn img {
      width: 60px;
      height: 60px;
    }

    .product-details {
      padding: 1rem;
    }

    .price-box h2 {
      font-size: 1.5rem;
    }

    .seller-profile {
      flex-direction: column;
      align-items: center;
      text-align: center;
    }

    .specifications table {
      font-size: 0.9rem;
    }

    .specifications td {
      padding: 0.5rem;
    }
  }

  @media (max-width: 480px) {
    .product-title {
      font-size: 1.5rem;
    }

    .main-image img {
      max-height: 250px;
    }

    .thumbnail-btn img {
      width: 50px;
      height: 50px;
    }

    .price-box h2 {
      font-size: 1.3rem;
    }

    .contact-btn {
      padding: 0.6rem;
      font-size: 11pt;
    }
  }
</style>
