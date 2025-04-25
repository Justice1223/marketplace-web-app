<script>
  import backgroundImg from "$lib/images/home-bg.png";
  import QuickSearch from "$lib/partials/QuickSearch.svelte";
  import PopularCategories from "$lib/partials/PopularCategories.svelte";
  import FeaturedListings from "$lib/partials/FeaturedListings.svelte";
  import { page } from "$app/stores";

  // Get product name from URL parameter
  $: productName = $page.url.searchParams.get('name') || "Macbook Computer";
  $: console.log("Product Name from URL:", productName); // Debug log
queueMicrotask
  // Product data
  $: product = {
    name: productName,
    price: 450,
    seller: "Andrew",
    category: "Electronics",
    location: "Dhaka Bangladesh",
    description: "Lorem ipsum dolor sit amet, consectetur adipisicing elit. Officia laudantium beatae quod perspiciatis, neque dolores eos rerum, ipsa iste cum culpa numquam amet provident eveniet pariatur.",
    specifications: {
      sellerPrice: "$450",
      added: "26th December",
      state: "Dhaka",
      brand: "Apple",
      condition: "Used",
      model: "2017",
      batteryLife: "23"
    }
  };

  $: console.log("Product object:", product); // Debug log

  // Image carousel state
  let currentSlide = 0;
  let slides = [
    "https://placehold.co/600x400?text=Product+Image+1",
    "https://placehold.co/600x400?text=Product+Image+2",
    "https://placehold.co/600x400?text=Product+Image+3"
  ];

  function nextSlide() {
    currentSlide = (currentSlide + 1) % slides.length;
  }

  function prevSlide() {
    currentSlide = (currentSlide - 1 + slides.length) % slides.length;
  }
</script>

<div class="product-page">
  <div class="container">
    <!-- Product Header -->
    <div class="product-header">
      <h1 class="product-title">{product.name}</h1>
      <div class="product-meta">
        <ul class="list-inline">
          <li><i class="fa fa-user"></i> By <a href="/user-profile">{product.seller}</a></li>
          <li><i class="fa fa-folder"></i> Category: <a href="/category">{product.category}</a></li>
          <li><i class="fa fa-map-marker"></i> Location: <a href="/location">{product.location}</a></li>
        </ul>
      </div>
    </div>

    <!-- Product Content -->
    <div class="product-content">
      <!-- Left Column - Images -->
      <div class="product-images">
        <div class="main-image">
          <img src={slides[currentSlide]} alt={product.name} />
          <button class="prev" on:click={prevSlide} aria-label="Previous image">❮</button>
          <button class="next" on:click={nextSlide} aria-label="Next image">❯</button>
        </div>
        <div class="thumbnail-strip">
          {#each slides as slide, i}
            <button 
              class="thumbnail-btn"
              class:active={i === currentSlide}
              on:click={() => currentSlide = i}
              on:keydown={(e) => e.key === 'Enter' && (currentSlide = i)}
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
          <h2>${product.price}</h2>
          <button class="contact-btn">Contact Seller</button>
          <button class="offer-btn">Make an Offer</button>
        </div>

        <div class="seller-info">
          <h3>Seller Information</h3>
          <p>Member Since Jun 27, 2023</p>
          <a href="/seller-ads">See all ads</a>
        </div>

        <div class="safety-tips">
          <h3>Safety Tips</h3>
          <ul>
            <li>Meet seller at a public place</li>
            <li>Check the item before you buy</li>
            <li>Pay only after collecting the item</li>
          </ul>
        </div>
      </div>
    </div>

    <!-- Product Tabs -->
    <div class="product-tabs">
      <div class="tabs-header">
        <button class="tab-btn active">Product Details</button>
        <button class="tab-btn">Specifications</button>
        <button class="tab-btn">Reviews</button>
      </div>

      <div class="tab-content">
        <div class="product-description">
          <h3>Product Description</h3>
          <p>{product.description}</p>
        </div>

        <div class="specifications">
          <h3>Product Specifications</h3>
          <table>
            {#each Object.entries(product.specifications) as [key, value]}
              <tr>
                <td>{key}</td>
                <td>{value}</td>
              </tr>
            {/each}
          </table>
        </div>
      </div>
    </div>
  </div>
</div>

<style>
  .product-page {
    padding: 2rem 0;
    background: #f8f9fa;
  }

  .container {
    max-width: 1200px;
    margin: 0 auto;
    padding: 0 1rem;
  }

  .product-header {
    margin-bottom: 3rem;
    text-align: center;
  }

  .product-title {
    font-size: 3.5rem;
    font-weight: 600;
    color: #333;
    margin-bottom: 1rem;
    text-align: center;
    text-transform: capitalize;
  }

  .product-meta {
    color: #666;
  }

  .list-inline {
    list-style: none;
    padding: 0;
    margin: 0;
    display: flex;
    gap: 2rem;
  }

  .list-inline a {
    color: #007bff;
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
    color: #28a745;
    margin-bottom: 1rem;
  }

  .contact-btn, .offer-btn {
    width: 100%;
    padding: 0.75rem;
    margin-bottom: 0.5rem;
    border: none;
    border-radius: 4px;
    cursor: pointer;
  }

  .contact-btn {
    background: #007bff;
    color: white;
  }

  .offer-btn {
    background: #28a745;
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

  .tabs-header {
    display: flex;
    gap: 1rem;
    margin-bottom: 1.5rem;
    border-bottom: 1px solid #dee2e6;
  }

  .tab-btn {
    padding: 0.75rem 1.5rem;
    border: none;
    background: none;
    cursor: pointer;
    color: #666;
  }

  .tab-btn.active {
    color: #007bff;
    border-bottom: 2px solid #007bff;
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
</style>