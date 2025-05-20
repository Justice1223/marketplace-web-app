<script lang="ts">
    import MaterialSymbol from "./MaterialSymbol.svelte";

    type FormErrorSet = {
        [key: string]: string[]
    };

    let { errors = $bindable<FormErrorSet>({}) } = $props();

    function removeError(elementName: string) {
        if (elementName in errors) {
            const newErrors = { ...errors };
            delete newErrors[elementName];
            errors = newErrors;
        }
    }

</script>

{#if Object.keys(errors).length > 0}
    <div class="error-container">
        {#each Object.entries(errors) as [name, messages]}
            {#each messages as message}
                <div class="error-box">
                    <button 
                        class="remove-button" 
                        onclick={() => removeError(name)}
                        aria-label="Remove error"
                    >
                        <MaterialSymbol name="close" />
                    </button>
                    <span class="error-content">
                        <strong>{name}:</strong> {message}
                    </span>
                </div>
            {/each}
        {/each}
    </div>
{/if}

<style>
    .error-container {
        display: flex;
        flex-direction: column;
        gap: 0.5rem;
        margin: 1rem 0;
    }

    .error-box {
        display: flex;
        justify-content: space-between;
        align-items: center;
        background-color: #fee2e2;
        border: 1px solid #ef4444;
        border-radius: 0.5rem;
        padding: 0.75rem 1rem;
        color: #991b1b;
    }

    .error-content {
        flex: 1;
    }

    .remove-button {
        background: none;
        border: none;
        color: #991b1b;
        font-size: 1.25rem;
        padding: 0 0.5rem;
        cursor: pointer;
        transition: color 0.2s;
    }

    .remove-button:hover {
        color: #7f1d1d;
    }
</style>
