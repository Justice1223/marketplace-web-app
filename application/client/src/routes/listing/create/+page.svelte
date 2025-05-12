<script lang="ts">
    import MaterialSymbol from "$lib/components/MaterialSymbol.svelte";
    import { goto } from "$app/navigation";

    let name = "";
    let description = "";
    let price = "";
    let category = "";
    let images: File[] = [];
    let previewImages: string[] = [];

    const categories = [
        { value: "books", label: "Books", icon: "menu_book" },
        { value: "electronics", label: "Electronics", icon: "memory" },
        { value: "furniture", label: "Furniture", icon: "chair" },
        { value: "clothing", label: "Clothing", icon: "checkroom" },
        { value: "other", label: "Other", icon: "category" }
    ];

    function handleImageUpload(event: Event) {
        const target = event.target as HTMLInputElement;
        const files = target.files;
        if (!files) return;

        for (let i = 0; i < files.length; i++) {
            const file = files[i];
            images.push(file);
            
            const reader = new FileReader();
            reader.onload = (e) => {
                if (e.target?.result) {
                    previewImages = [...previewImages, e.target.result as string];
                }
            };
            reader.readAsDataURL(file);
        }
    }

    function removeImage(index: number) {
        images = images.filter((_, i) => i !== index);
        previewImages = previewImages.filter((_, i) => i !== index);
    }

    async function handleSubmit() {
        // TODO: Implement form submission
        console.log({ name, description, price, category, images });
        goto("/listing");
    }
</script>

<div class="create-listing-container">
    <h2>Create New Listing</h2>
    
    <form on:submit|preventDefault={handleSubmit} class="listing-form">
        <div class="form-section">
            <div class="field">
                <label for="name">
                    <MaterialSymbol name="title" />
                    Listing Title
                </label>
                <input
                    type="text"
                    id="name"
                    bind:value={name}
                    placeholder="Enter a descriptive title"
                    required
                />
            </div>
            <div class="row-fields">
                <div class="field less-compact-field">
                    <label for="category">
                        <MaterialSymbol name="category" />
                        Category
                    </label>
                    <select id="category" bind:value={category} required>
                        <option value="" disabled selected>Select a category</option>
                        {#each categories as { value, label, icon }}
                            <option value={value}>
                                {label}
                            </option>
                        {/each}
                    </select>
                </div>
                <div class="field compact-field">
                    <label for="price">
                        <MaterialSymbol name="attach_money" />
                        Price
                    </label>
                    <input
                        type="number"
                        id="price"
                        bind:value={price}
                        placeholder="0.00"
                        min="0"
                        step="0.01"
                        required
                    />
                </div>
            </div>

            <div class="field">
                <label for="description">
                    <MaterialSymbol name="description" />
                    Description
                </label>
                <textarea
                    id="description"
                    bind:value={description}
                    placeholder="Describe your item in detail"
                    required
                ></textarea>
            </div>
        </div>

        <div class="form-section">
            <div class="field">
                <label>
                    <MaterialSymbol name="add_photo_alternate" />
                    Images
                </label>
                <div 
                    class="upload-box" 
                    on:click={() => {
                        const input = document.getElementById('image-upload');
                        if (input) input.click();
                    }}
                    on:keydown={(e) => {
                        if (e.key === 'Enter' || e.key === ' ') {
                            const input = document.getElementById('image-upload');
                            if (input) input.click();
                        }
                    }}
                    role="button"
                    tabindex="0"
                >
                    <MaterialSymbol name="cloud_upload" />
                    <p>Click to upload images</p>
                    <p class="upload-hint">(Maximum 5 images)</p>
                </div>
                <input
                    type="file"
                    id="image-upload"
                    accept="image/*"
                    multiple
                    on:change={handleImageUpload}
                    style="display: none"
                />
                
                {#if previewImages.length > 0}
                    <div class="thumbnails">
                        {#each previewImages as image, i}
                            <div class="thumbnail-container">
                                <img src={image} alt="Preview" />
                                <button
                                    type="button"
                                    class="remove-image"
                                    on:click={() => removeImage(i)}
                                >
                                    <MaterialSymbol name="close" />
                                </button>
                            </div>
                        {/each}
                    </div>
                {/if}
            </div>
        </div>

        <div class="form-actions">
            <i>May take up to 24 hours for listing to be approved</i>
            <div>
                <button type="button" class="cancel-button" on:click={() => goto("/")}>
                    Cancel
                </button>
                <button type="submit" class="submit-button">
                    Create Listing
                </button>
            </div>
        </div>
    </form>
</div>

<style>
    .create-listing-container {
        max-width: 800px;
        margin: 2rem auto;
        padding: 0 1rem;
    }

    h2 {
        margin-bottom: 2rem;
        text-align: center;
    }


    .listing-form {
        background: white;
        padding: 2.8em;
        border-radius: 12px;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
    }

    .form-section {
        margin-bottom: 1.5rem;
    }

    .field {
        margin-bottom: 1.5rem;
    }

    .field label {
        display: flex;
        align-items: center;
        gap: 0.5rem;
        font-weight: 500;
        margin-bottom: 0.5rem;
        color: var(--text-color, #333);
    }

    input, textarea, select {
        width: 100%;
        border: 1px solid var(--border-color, #ddd);
        border-radius: 6px;
        font-size: 1rem;
    }

    textarea {
        resize: vertical;
        min-height: 120px;
    }

    .upload-box {
        width: 100%;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        height: 200px;
        border: 2px dashed var(--border-color, #ddd);
        border-radius: 8px;
        cursor: pointer;
        font-size: 1.2rem;
        margin-bottom: 1rem;
        background: #fafafa;
        transition: all 0.3s ease;
    }

    .upload-box:hover {
        border-color: var(--primary-color, #4A1B7F);
        background: rgba(74, 27, 127, 0.05);
    }

    .upload-hint {
        font-size: 0.9rem;
        color: #666;
        margin-top: 0.5rem;
    }

    .thumbnails {
        display: flex;
        gap: 0.5rem;
        flex-wrap: wrap;
    }

    .thumbnail-container {
        position: relative;
        width: 80px;
        height: 80px;
    }

    .thumbnails img {
        width: 100%;
        height: 100%;
        object-fit: cover;
        border-radius: 6px;
        border: 1px solid var(--border-color, #ddd);
    }

    .remove-image {
        position: absolute;
        top: -8px;
        right: -8px;
        width: 24px;
        height: 24px;
        border-radius: 50%;
        background: white;
        border: 1px solid var(--border-color, #ddd);
        display: flex;
        align-items: center;
        justify-content: center;
        padding: 0;
        cursor: pointer;
    }

    .form-actions {
        display: flex;
        justify-content: space-between;
        gap: 1rem;
        margin-top: 2rem;
    }

    .cancel-button {
        background: #f5f5f5;
        color: var(--text-color, #333);
        border: 1px solid var(--border-color, #ddd);
    }

    .submit-button {
        background: var(--primary-color, #4A1B7F);
        color: white;
        border: none;
    }

    .cancel-button:hover {
        background: #e0e0e0;
    }

    .submit-button:hover {
        background: var(--secondary-color, #DAA520);
    }

    :global(.material-symbols-outlined) {
        font-size: 20px;
    }

    .row-fields {
        display: flex;
        gap: 2rem;
        align-items: flex-end;
        margin-bottom: 1.5rem;
    }
    .compact-field {
        flex: 0 0 auto;
        min-width: 0;
    }
    #category {
        width: 30ch;
        min-width: 8ch;
        max-width: 100%;
    }
    #price {
        width: 10ch;
        min-width: 6ch;
        max-width: 100%;
    }
</style>