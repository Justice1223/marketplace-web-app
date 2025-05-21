<script lang="ts">
    import MaterialSymbol from "$lib/components/MaterialSymbol.svelte";
    import FormErrors from "$lib/components/FormErrors.svelte";
    import { goto } from "$app/navigation";
    import { onMount } from "svelte";
    import { getCategories, whoami } from "$lib/requests";
    import {local} from "$lib/origin.js"
    import Cookies from 'js-cookie'

    let form: HTMLFormElement | null = $state(null);
    let categories = $state([]);

    let user = $state({ user_details: null });
    let formErrors = $state({});

    let imageInput: HTMLInputElement | null = $state(null);
    let selectedFiles: File[] = $state([]);
    let previewImages: string[] = $state([]);

    onMount(async () => {
        user = await whoami();
        if (!user.user_details) {
            goto("/login");
        }

        categories = await getCategories();
    });

    function updatePreviews(files: FileList | null) {
        previewImages = [];
        selectedFiles = [];
        if (files) {
            for (let i = 0; i < files.length && i < 5; i++) {
                const file = files[i];
                selectedFiles.push(file);
                previewImages.push(URL.createObjectURL(file));
            }
        }
    }

    function handleFileChange(event: Event) {
        const input = event.target as HTMLInputElement;
        updatePreviews(input.files);
    }

    function removeImage(index: number) {
        selectedFiles.splice(index, 1);
        previewImages.splice(index, 1);
        // Update the file input value
        if (imageInput) {
            const dt = new DataTransfer();
            selectedFiles.forEach((file) => dt.items.add(file));
            imageInput.files = dt.files;
        }
    }

    async function handleSubmit() {
        // TODO: Implement form submission
        console.log("Handling submit");
        const data = new FormData(form);

        const csrfToken = Cookies.get("csrf_access_token");
        const response = await fetch(`${local}/api/listing`, {
            method: "POST",
            credentials: "include",
            headers: {
                "X-CSRF-TOKEN": csrfToken,
            },
            body: data,
        });

        const responseData = await response.json();
        if (!response.ok) {
            formErrors = responseData.errors || {"message": ["Invalid listing information"]};
        } else {
            goto(`/listing/${responseData.listing_id}`);
        }
        //goto("/listing");
    }
</script>

<div class="create-listing-container">
    <h2>Create New Listing</h2>

    <form onsubmit={handleSubmit} bind:this={form} class="listing-form">
        <FormErrors bind:errors={formErrors} />
        <div class="form-section">
            <div class="field">
                <label for="name">
                    <MaterialSymbol name="title" />
                    Listing Title
                </label>
                <input
                    type="text"
                    id="name"
                    name="prod_name"
                    placeholder="Enter a descriptive title"
                    required
                />
            </div>

            <div class="field">
                <label for="header">
                    <MaterialSymbol name="info" />
                    Listing Header
                </label>
                <input
                    type="text"
                    id="header"
                    name="header_text"
                    placeholder="Enter a catchy description"
                    required
                />
            </div>

            <div class="row-fields">
                <div class="field less-compact-field">
                    <label for="category">
                        <MaterialSymbol name="category" />
                        Category
                    </label>
                    <select name="category" id="category" required>
                        <option value="" disabled selected
                            >Select a category</option
                        >
                        {#each categories.categories as category}
                            <option value={category.category_id}>
                                {category.category_name}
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
                        name="selling_price"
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
                    placeholder="Describe your item in detail"
                    name="details_text"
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
                    onclick={() => {
                        const input = document.getElementById("image-upload");
                        if (input) input.click();
                    }}
                    onkeydown={(e) => {
                        if (e.key === "Enter" || e.key === " ") {
                            const input =
                                document.getElementById("image-upload");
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
                    name="prod_images"
                    style="display: none"
                    bind:this={imageInput}
                    onchange={handleFileChange}
                />

                {#if previewImages.length > 0}
                    <div class="thumbnails">
                        {#each previewImages as image, i}
                            <div class="thumbnail-container">
                                <img src={image} alt="Preview" />
                                <button
                                    type="button"
                                    class="remove-image"
                                    onclick={() => removeImage(i)}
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
                <button
                    type="button"
                    class="cancel-button"
                    onclick={() => goto("/")}
                >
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

    input,
    textarea,
    select {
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
        border-color: var(--primary-color, #4a1b7f);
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
        background: var(--primary-color, #4a1b7f);
        color: white;
        border: none;
    }

    .cancel-button:hover {
        background: #e0e0e0;
    }

    .submit-button:hover {
        background: var(--secondary-color, #daa520);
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
