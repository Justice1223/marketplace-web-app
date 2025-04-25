# Contact Page
<script>
    let showLocationPicker = false;
    let selectedLocation = '';
    let message = '';
    
    // Mock data - replace with actual data from your store/props
    let seller = {
        name: 'John Doe'
    };
    
    let product = {
        name: 'Sample Product'
    };

    const locations = [
        { id: 'A', name: 'Location A', details: 'Campus Center' },
        { id: 'B', name: 'Location B', details: 'Library' },
        { id: 'C', name: 'Location C', details: 'Student Union' }
    ];

    function toggleLocationPicker() {
        showLocationPicker = !showLocationPicker;
    }

    function selectLocation(location) {
        selectedLocation = location.name;
        showLocationPicker = false;
    }

    function handleSubmit() {
        // TODO: Implement form submission
        console.log({
            seller: seller.name,
            product: product.name,
            location: selectedLocation,
            message
        });
    }

    function handleCancel() {
        // TODO: Implement cancel action
        history.back();
    }
</script>

<div class="contact-container">
    <div class="contact-form">
        <h1>Contact</h1>
        
        <div class="form-group">
            <label>Seller:</label>
            <span>{seller.name}</span>
        </div>

        <div class="form-group">
            <label>Product:</label>
            <span>{product.name}</span>
        </div>

        <div class="form-group">
            <label>Meeting Location:</label>
            <div class="location-field">
                <input 
                    type="text" 
                    placeholder="Select a location" 
                    readonly 
                    value={selectedLocation}
                    on:click={toggleLocationPicker}
                />
                <button class="location-button" on:click={toggleLocationPicker}>
                    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <path d="M12 2C8.13 2 5 5.13 5 9c0 5.25 7 13 7 13s7-7.75 7-13c0-3.87-3.13-7-7-7z"/>
                        <circle cx="12" cy="9" r="2.5"/>
                    </svg>
                </button>
            </div>
            
            {#if showLocationPicker}
                <div class="location-picker">
                    <div class="location-list">
                        {#each locations as location}
                            <button 
                                class="location-option" 
                                on:click={() => selectLocation(location)}
                            >
                                <strong>{location.name}</strong>
                                <span>{location.details}</span>
                            </button>
                        {/each}
                    </div>
                    <div class="location-map">
                        <!-- Replace with actual map component -->
                        <div class="mock-map">
                            {#each locations as location}
                                <div 
                                    class="map-marker"
                                    on:click={() => selectLocation(location)}
                                >
                                    {location.id}
                                </div>
                            {/each}
                        </div>
                    </div>
                </div>
            {/if}
        </div>

        <div class="form-group">
            <label>Message:</label>
            <textarea 
                bind:value={message}
                placeholder="Type your message here..."
                rows="4"
            ></textarea>
        </div>

        <div class="button-group">
            <button class="cancel-button" on:click={handleCancel}>Cancel</button>
            <button class="submit-button" on:click={handleSubmit}>Submit</button>
        </div>
    </div>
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

    h1 {
        color: #4C6EF5;
        margin: 0 0 2rem 0;
        padding-bottom: 1rem;
        border-bottom: 2px solid #4C6EF5;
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
        resize: vertical;
        min-height: 100px;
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

    .location-button svg {
        width: 24px;
        height: 24px;
    }

    .location-picker {
        margin-top: 1rem;
        border: 1px solid #ddd;
        border-radius: 8px;
        overflow: hidden;
    }

    .location-list {
        border-bottom: 1px solid #ddd;
    }

    .location-option {
        width: 100%;
        padding: 1rem;
        text-align: left;
        background: none;
        border: none;
        border-bottom: 1px solid #eee;
        cursor: pointer;
        display: flex;
        flex-direction: column;
    }

    .location-option:hover {
        background: #f8f9fa;
    }

    .location-option strong {
        color: #333;
        margin-bottom: 0.25rem;
    }

    .location-option span {
        color: #666;
        font-size: 0.9rem;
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