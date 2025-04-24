<script>
  import MaterialSymbol from "$lib/components/MaterialSymbol.svelte";

</script>
<div class="centered-container">
  <div class="search-container">
    <form>
      <input type="text" size="50" placeholder="Find what you need..."/>
      <select>
        <option>Category</option>
        <option>Books</option>
        <option>Electronics</option>
        <option>Furniture</option>
      </select>
      <input type="submit" value="Search Now">
    </form>
  </div>
</div>

<style>
  .search-container {
    min-height: 10em;
    background-color: white;
    box-shadow: -1px 3px 6px rgba(0, 0, 0, 0.12);
    border-radius: 0.4em;
    padding: 0 2em;
    display: flex;
    flex-direction: column;
    justify-content: center;
  }
  .centered-container {
    width: 100%;
    display: flex;
    flex-direction: row;
    justify-content: center;
    transform: translateY(-5em);
  }

  input[type="text"] {
    font-size: 11pt;
    padding: 0.8em 0.4em;
    color: gray;
  }

  input[type="submit"] {
    padding: 0 2em;
    background-color: goldenrod;
    color: white;
    border: none;
    font-size: 16pt;
  }

  select {
    font-size: 11pt;
    color: gray;
    padding-right: 10em;
  }

  form {
    width: 100%;
    display: flex;
    flex-direction: row;
    justify-content: center;
    gap: 0.2em;
  }

  form input {
    border: 0.1em solid darkgray;
  }

  * {
    color: black;
  }
</style>
