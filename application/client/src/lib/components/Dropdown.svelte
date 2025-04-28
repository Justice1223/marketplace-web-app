<script lang="ts">

  let {position = 'bottom', align = 'start', children, anchorElement} = $props();
  
  let dropdownVisible = $state(false);
  let triggerRect: DOMRect;

  let dropdownElement = $state<HTMLDivElement>();

  
  
  export function show() {
    dropdownVisible = true;
    updatePosition();
  }
  
  export function hide() {
    dropdownVisible = false;
  }


  function updatePosition() {
    if (!dropdownElement || !anchorElement) return;

    triggerRect = anchorElement.getBoundingClientRect();
    const dropdownRect = dropdownElement.getBoundingClientRect();
    
    let top = 0;
    let left = 0;
    
    // Calculate position based on the specified position and alignment
    switch (position) {
      case 'top':
        top = triggerRect.top - dropdownRect.height;
        break;
      case 'bottom':
        top = triggerRect.bottom;
        break;
      case 'left':
        left = triggerRect.left - dropdownRect.width;
        break;
      case 'right':
        left = triggerRect.right;
        break;
    }
    
    // Calculate horizontal alignment
    switch (align) {
      case 'start':
        left = triggerRect.left;
        break;
      case 'center':
        left = triggerRect.left + (triggerRect.width - dropdownRect.width) / 2;
        break;
      case 'end':
        left = triggerRect.right - dropdownRect.width;
        break;
    }
    
    dropdownElement.style.top = `${top}px`;
    dropdownElement.style.left = `${left}px`;
  }
  
  // Update position on window resize
  if (typeof window !== 'undefined') {
    window.addEventListener('resize', updatePosition);
  }

</script>

<div
  class="dropdown-container"
  role="menu"
  tabindex="0"
  onmouseenter={show}
  onmouseleave={hide}
>
  
  {#if dropdownVisible}
    <div
      class="dropdown-content"
      role="menu"
      bind:this={dropdownElement}
      tabindex="0"
      onmouseenter={show}
      onmouseleave={hide}
    >
      {@render children()}
    </div>
  {/if}
</div>

<style>
  .dropdown-container {
    position: relative;
    display: inline-block;
  }
  
  .dropdown-content {
    position: fixed;
    z-index: 1000;
    background: white;
    border-radius: 4px;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.15);
    min-width: 160px;
    padding: 0.5rem;
  }
</style> 