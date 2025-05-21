<script lang="ts">
  import MaterialSymbol from "$lib/components/MaterialSymbol.svelte";
    import { getAllLocations, whoami } from "$lib/requests";
    import { onMount } from "svelte";
    import Cookies from "js-cookie"
    import { goto } from "$app/navigation";

    import {local} from "$lib/origin.js";
    import FormErrors from "$lib/components/FormErrors.svelte";

    let showLocationPicker = $state(false);
    let selectedLocationName = $state("Select a location");
    let selectedLocation = $state();
    let message = $state();

    let {data} = $props();
    
    // Mock data - replace with actual data from your store/props
    let seller = $derived(data.seller);

    let form: HTMLFormElement | null = $state(null);
    
    let product = $derived(data.listing);

    let formErrors = $state({});

    // Add date field, prefilled with today's date
    let today = new Date().toISOString().slice(0, 10);

    let locations = $state([]);
    let user = $state({user_details: null});

    function toggleLocationPicker() {
        showLocationPicker = !showLocationPicker;
    }

 
    function selectLocation(location) {
        selectedLocation = location.location_id;
        selectedLocationName = location.location_name;
        showLocationPicker = false;
    }

    async function handleSubmit() {
        if (form == null) return;

        const formData = new FormData(form);


        const csrfToken = Cookies.get("csrf_access_token");
        const response = await fetch(`${local}/api/message`, {
            method: 'POST',
            credentials: "include",
            headers: {
                "X-CSRF-TOKEN": csrfToken,
            },
            body: formData,
        });

        const responseData = await response.json();
        if (!response.ok) {
            formErrors = responseData.errors || {"message": ["Invalid listing information"]};
        } else {
            goto(`/dashboard/${user.user_details.user_id}`);
        }
    }

    function handleCancel() {
        history.back();
    }

    onMount(async () => {
        const csrfToken = Cookies.get("csrf_access_token");
        user = await whoami(csrfToken);
        if (!user.user_details) {
            goto("/login");
        }

        locations = await getAllLocations();
    });
</script>

<div class="contact-container">
    <form class="contact-form" bind:this={form}>
        <h2>Contact</h2>
        <FormErrors bind:errors={formErrors} />
        <div class="form-group">
            <label for="seller">Seller:</label>
            <input 
                type="text" 
                id="seller" 
                value={seller.username} 
                readonly 
            />
            <input type="hidden" name="reciever" value={seller.user_id} />
            <input type="hidden" name="sender" value={user.user_details?.user_id ?? -1} />
        </div>

        <div class="form-group">
            <label for="product">Product:</label>
            <input 
                type="text" 
                id="product" 
                value={product.prod_name} 
                readonly 
            />
            <input type="hidden" name="listing" value={product.listing_id} />
        </div>

        <div class="form-group">
            <label for="date">Date:</label>
            <input 
                type="date" 
                id="date" 
                value={today} 
                readonly 
            />
        </div>

        <div class="form-group">
            <label for="location">Meeting Location:</label>
            <div class="location-field">
                <input 
                    type="text" 
                    id="location"
                    placeholder="Select a location" 
                    readonly 
                    value={selectedLocationName}
                    onclick={toggleLocationPicker}
                />
                <button 
                    type="button"
                    class="location-button" 
                    onclick={toggleLocationPicker}
                >
                    <MaterialSymbol name="location_on" />
                </button>
            </div>
            
            {#if showLocationPicker}
                <div class="location-picker">
                    <div class="location-list">
                        {#each locations as location}
                            <button 
                                type="button"
                                class="location-option" 
                                onclick={() => selectLocation(location)}
                            >
                                <strong>{location.location_name}</strong>
                                <span>{location.longitude} {location.latitude}</span>
                            </button>
                        {/each}
                    </div>
                    <div class="location-map">
                        <!-- Replace with actual map component -->
                        <div class="mock-map">
                            {#each locations as location}
                                <button 
                                    type="button"
                                    class="map-marker"
                                    onclick={() => selectLocation(location)}
                                >
                                    {location.location_id}
                                </button>
                            {/each}
                        </div>
                    </div>
                </div>
            {/if}
            <select hidden name="location" bind:value={selectedLocation} required>
                {#each locations as location} 
                    <option value={location.location_id}></option>
                {/each}
            </select>
        </div>

        <div class="form-group">
            <label for="message">Message:</label>
            <textarea 
                id="message"
                name="message_text"
                bind:value={message}
                placeholder="Type your message here..."
                rows="4"
            ></textarea>
        </div>

        <div class="button-group">
            <button 
                type="button"
                class="cancel-button" 
                onclick={handleCancel}
            >
                Cancel
            </button>
            <input type="submit" 
                class="submit-button"
                value="Send"
                onclick={handleSubmit}
            >
        </div>
    </form>
</div>

<style>
    .contact-container {
        max-width: 600px;
        margin: 2rem auto;
        padding: 0 1rem;
    }

    .contact-form {
        background: white;
        padding: 2rem;
        border-radius: 12px;
        box-shadow: 0 2px 4px rgba(76, 110, 245, 0.1);
    }

    h2 {
        color: var(--primary-color);
        margin: 0 0 2rem 0;
        padding-bottom: 1rem;
        border-bottom: 2px solid var(--primary-color);
    }

    .form-group {
        margin-bottom: 1.5rem;
    }

    label {
        display: block;
        color: #333;
        margin-bottom: 0.5rem;
        font-weight: 500;
    }

    input, textarea {
        width: 100%;
        padding: 0.75rem;
        border: 1px solid #ddd;
        border-radius: 6px;
        font-size: 1rem;
    }

    textarea {
        min-height: 100px;
        resize: none;
    }

    .location-field {
        display: flex;
        gap: 0.5rem;
    }

    .location-button {
        background: #4C6EF5;
        border: none;
        border-radius: 6px;
        width: 42px;
        height: 42px;
        display: flex;
        align-items: center;
        justify-content: center;
        cursor: pointer;
        color: white;
        padding: 0.5rem;
    }


    .location-picker {
        margin-top: 1rem;
        border: 1px solid #ddd;
        border-radius: 8px;
        overflow: hidden;
    }

    .location-list {
        max-height: calc(3 * 3rem); /* Assuming each location option is about 3rem tall */
        overflow-y: auto;
        border: 1px solid #e5e7eb;
        border-radius: 0.5rem;
        margin-top: 0.5rem;
    }

    .location-option {
        width: 100%;
        padding: 0.75rem 1rem;
        text-align: left;
        border: none;
        border-bottom: 1px solid #e5e7eb;
        background: white;
        cursor: pointer;
        display: flex;
        flex-direction: column;
        color: black;
        gap: 0.25rem;
    }

    .location-option:last-child {
        border-bottom: none;
    }

    .location-option:hover {
        background-color: #f3f4f6;
    }

    /* Customize scrollbar */
    .location-list::-webkit-scrollbar {
        width: 8px;
    }

    .location-list::-webkit-scrollbar-track {
        background: #f1f1f1;
        border-radius: 4px;
    }

    .location-list::-webkit-scrollbar-thumb {
        background: #888;
        border-radius: 4px;
    }

    .location-list::-webkit-scrollbar-thumb:hover {
        background: #555;
    }

    .location-map {
        height: 200px;
        background: #f8f9fa;
        padding: 1rem;
    }

    .mock-map {
        height: 100%;
        background: #fff;
        border-radius: 6px;
        position: relative;
        border: 1px solid #ddd;
    }

    .map-marker {
        position: absolute;
        width: 30px;
        height: 30px;
        background: #4C6EF5;
        color: white;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        cursor: pointer;
        font-weight: bold;
        box-shadow: 0 2px 4px rgba(0,0,0,0.2);
    }

    .map-marker:nth-child(1) { top: 30%; left: 20%; }
    .map-marker:nth-child(2) { top: 50%; left: 50%; }
    .map-marker:nth-child(3) { top: 70%; left: 80%; }

    .button-group {
        display: flex;
        gap: 1rem;
        margin-top: 2rem;
    }

    .cancel-button, .submit-button {
        padding: 0.75rem 1.5rem;
        border-radius: 6px;
        font-size: 1rem;
        cursor: pointer;
        border: none;
        flex: 1;
    }

    .cancel-button {
        background: #f8f9fa;
        color: #666;
        border: 1px solid #ddd;
    }

    .submit-button {
        background: #4C6EF5;
        color: white;
    }

    .cancel-button:hover {
        background: #e9ecef;
    }

    .submit-button:hover {
        background: #3b5bdb;
    }

    @media (max-width: 480px) {
        .contact-container {
            margin: 1rem auto;
        }

        .contact-form {
            padding: 1.5rem;
        }

        .button-group {
            flex-direction: column;
        }
    }
</style> 
