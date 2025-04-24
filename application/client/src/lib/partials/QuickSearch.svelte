<div class="centered-container">
  <div class="search-container">
    <form>
      <input type="text" size="50" placeholder="Find what you need..."/>
      <select>
        <option>Categories</option>
        <option>Potato</option>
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

  form {
    width: 100%;
    display: flex;
    flex-direction: row;
    justify-content: center;
    gap: 1em;
  }

  * {
    color: black;
  }
</style>
