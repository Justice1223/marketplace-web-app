<script lang="ts">
  import backgroundImg from "$lib/images/home-bg.png";
  import QuickSearch from "$lib/partials/QuickSearch.svelte";
  import PopularCategories from "$lib/partials/PopularCategories.svelte";
  import FeaturedListings from "$lib/partials/FeaturedListings.svelte";

  let listingName = '';
  let description = '';
  let price = '';
  let categories: string[] = [];
  let newCategory = '';
  let images: File[] = [];
  let imagePreviews: string[] = [];

  function handleFileChange(event: Event) {
    const target = event.target as HTMLInputElement;
    const files = target.files;
    if (files) {
      for (const file of files) {
        const url = URL.createObjectURL(file);
        imagePreviews.push(url);
        images.push(file);
      }
    }
  }

  function addCategory() {
    if (newCategory.trim() !== '') {
      categories.push(newCategory.trim());
      newCategory = '';
    }
  }

  function submitListing() {
    alert("✅ Listing submitted successfully!");
    // Reset for demonstration
    listingName = '';
    description = '';
    price = '';
    categories = [];
    newCategory = '';
    images = [];
    imagePreviews = [];
  }

  function cancelListing() {
    listingName = '';
    description = '';
    price = '';
    categories = [];
    newCategory = '';
    images = [];
    imagePreviews = [];
  }
</script>

<div class="listing-page">
  <main class="listing-editor">
    <h1>Create New Listing</h1>
    
    <div class="listing-content">
      <div class="info-column">
        <div class="field">
          <label for="listing-name">Listing Name ✏️</label>
          <input 
            id="listing-name"
            type="text" 
            bind:value={listingName} 
            placeholder="Enter a descriptive title for your listing..." 
            maxlength="100"
            required
          />
          <div class="field-hint">Maximum 100 characters</div>
        </div>

        <div class="field">
          <label for="listing-description">Description ✏️</label>
          <textarea 
            id="listing-description"
            rows="6" 
            bind:value={description} 
            placeholder="Provide detailed information about your item. Include condition, features, and any relevant details..."
            maxlength="1000"
            required
          ></textarea>
          <div class="field-hint">Maximum 1000 characters</div>
        </div>

        <div class="field">
          <label>Categories</label>
          <div class="category-bar">
            <input type="text" bind:value={newCategory} placeholder="New category..." />
            <button on:click={addCategory}>➕</button>
          </div>
          <div class="category-list">
            {#each categories as cat}
              <span class="chip">{cat}</span>
            {/each}
          </div>
        </div>

        <div class="field">
          <label>Price</label>
          <input type="number" min="0" step="0.01" bind:value={price} placeholder="$0.00" />
        </div>

        <div class="actions">
          <button class="cancel" on:click={cancelListing}>❌ Cancel</button>
          <button class="submit" on:click={submitListing}>✅ Submit</button>
        </div>
      </div>

      <div class="upload-column">
        <label for="upload" class="upload-box">
          <div>⬆️ Upload</div>
          <input id="upload" type="file" multiple on:change={handleFileChange} hidden />
        </label>

        <!-- Image Previews -->
        <div class="thumbnails">
          {#each imagePreviews as src}
            <img src={src} alt="Preview" />
          {/each}
        </div>
      </div>
    </div>
  </main>
</div>

<style>
  .listing-page {
    padding: 2rem;
    background: #f8f9fa;
    min-height: 100vh;
  }

  .listing-editor {
    max-width: 1200px;
    margin: 0 auto;
    display: flex;
    flex-direction: column;
    gap: 2rem;
  }

  h1 {
    text-align: center;
    color: #333;
    margin-bottom: 2rem;
  }

  .listing-content {
    display: flex;
    gap: 2rem;
    align-items: flex-start;
  }

  .upload-column {
    flex: 0 0 300px;
    position: sticky;
    top: 2rem;
  }

  .info-column {
    flex: 1;
    min-width: 0;
  }

  .upload-box {
    display: block;
    width: 100%;
    height: 200px;
    border: 2px dashed #ccc;
    border-radius: 8px;
    text-align: center;
    padding: 2rem;
    cursor: pointer;
    font-size: 1.2rem;
    margin-bottom: 1rem;
    background: #fafafa;
  }

  .thumbnails {
    display: flex;
    gap: 0.5rem;
    flex-wrap: wrap;
  }

  .thumbnails img {
    width: 80px;
    height: 80px;
    object-fit: cover;
    border-radius: 6px;
    border: 1px solid #ccc;
  }

  .field {
    margin-bottom: 1.5rem;
  }

  .field label {
    display: block;
    font-weight: bold;
    margin-bottom: 0.5rem;
    color: #333;
  }

  .field-hint {
    font-size: 0.8rem;
    color: #666;
    margin-top: 0.25rem;
  }

  input[type="text"], input[type="number"], textarea {
    width: 100%;
    padding: 0.8rem;
    border: 1px solid #ccc;
    border-radius: 6px;
    box-sizing: border-box;
    font-size: 1rem;
    transition: border-color 0.2s ease;
  }

  input[type="text"]:focus, input[type="number"]:focus, textarea:focus {
    outline: none;
    border-color: #007BFF;
    box-shadow: 0 0 0 2px rgba(0, 123, 255, 0.1);
  }

  textarea {
    resize: vertical;
    min-height: 120px;
  }

  .category-bar {
    display: flex;
    gap: 0.5rem;
    margin-bottom: 0.5rem;
  }

  .chip {
    display: inline-block;
    background: #e0e0e0;
    padding: 0.3rem 0.6rem;
    border-radius: 12px;
    margin-right: 0.3rem;
    font-size: 0.9rem;
    color: #333;
  }

  .actions {
    display: flex;
    gap: 1rem;
    margin-top: 1rem;
  }

  .cancel, .submit {
    padding: 0.75rem 1.5rem;
    font-size: 1rem;
    border: none;
    border-radius: 6px;
    cursor: pointer;
  }

  .cancel {
    background-color: #ccc;
    color: #333;
  }

  .submit {
    background-color: #007BFF;
    color: white;
  }

  @media (max-width: 768px) {
    .listing-content {
      flex-direction: column;
    }

    .upload-column {
      flex: none;
      width: 100%;
      position: static;
    }
  }
</style>
