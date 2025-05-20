<script lang="ts">
  import { fade, scale } from 'svelte/transition';
  
  const { isOpen: initialIsOpen = false, closeOnClickOutside = true, children } = $props();
  let isOpen = $state(initialIsOpen);

 
  
  function handleClose() {
    isOpen = false;
  }
  
  function handleBackdropClick(event: MouseEvent) {
    if (closeOnClickOutside && event.target === event.currentTarget) {
      handleClose();
    }
  }

  function handleKeydown(event: KeyboardEvent) {
    if (event.key === 'Escape') {
      handleClose();
    }
  }
</script>

{#if isOpen}
  <div 
    class="modal-backdrop" 
    onclick={handleBackdropClick}
    onkeydown={handleKeydown}
    role="button"
    tabindex="0"
    transition:fade={{ duration: 200 }}
  >
    <div 
      class="modal-content"
      transition:scale={{ duration: 200, start: 0.95 }}
    >
      {@render children()}
    </div>
  </div>
{/if}

<style>
  .modal-backdrop {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background-color: rgba(0, 0, 0, 0.5);
    display: flex;
    justify-content: center;
    align-items: center;
    z-index: 1000;
  }

  .modal-content {
    background: white;
    padding: 2rem;
    border-radius: 8px;
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    max-width: 90%;
    max-height: 90vh;
    overflow-y: auto;
    position: relative;
  }
</style> 