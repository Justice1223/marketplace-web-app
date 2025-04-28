<script>
  import { onMount } from "svelte";
  import { writable } from "svelte/store";

  let {
    verticalPadding = "0.5rem",
    length = 100,
    placeholder = "Type something...",
    horizontalPadding = "1rem",
    storageKey = "default-input",
    value = $bindable(''),
  } = $props();
  // Create a writable store for the input value


  // Load value from sessionStorage on mount
  onMount(() => {
    const savedValue = sessionStorage.getItem(storageKey);
    if (savedValue) {
      value = savedValue;
    }

    // Subscribe to changes and save to sessionStorage
    const unsubscribe = () => {
      sessionStorage.setItem(storageKey, value);
    };

    return () => unsubscribe();
  });

  // function to clear the input including the store
  export function clearInput() {
    sessionStorage.removeItem(storageKey);
  }

  function handleInput(event) {
    sessionStorage.setItem(storageKey, event.target.value);
  }
</script>

<div
  style="--horizontal-padding: {horizontalPadding}; --vertical-padding: {verticalPadding}"
>
  <input
    type="text"
    bind:value={value}
    {placeholder}
    size={length}
    class="persistent-input"
    oninput={handleInput}
  />
</div>

<style>
  .persistent-input {
    width: 100%;
    padding: var(--vertical-padding) var(--horizontal-padding);
    border: 1px solid #e0e0e0;
    border-radius: 4px;
    font-size: 1rem;
    transition: border-color 0.2s ease;
    background-color: white;
  }

  .persistent-input:focus {
    outline: none;
    border-color: var(--primary-color);
    box-shadow: 0 0 0 2px rgba(218, 165, 32, 0.1);
  }

  .persistent-input::placeholder {
    color: #a0a0a0;
  }
</style>
