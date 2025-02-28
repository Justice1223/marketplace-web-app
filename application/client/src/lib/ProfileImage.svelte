<script>
    const { imageSrc, altText} = $props();
</script>

{#if imageSrc}
    <img class="card" src="/image/{imageSrc}" alt={altText}>
{:else}
    <img class="card" src="/image/profile_Default.jpg" alt="Default profile">
{/if}

<style>
.card {
    border-radius: 50%;
    width: 80px;
    height: 80px;
    object-fit: cover;
}
</style>