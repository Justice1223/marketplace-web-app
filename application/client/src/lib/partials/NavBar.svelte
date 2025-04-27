<script>
    import MaterialSymbol from "$lib/components/MaterialSymbol.svelte";
    import logo from "$lib/images/logo.png"
    import PersistentInput from "$lib/components/PersistentInput.svelte";
    import Dropdown from "$lib/components/Dropdown.svelte"; 

    /**
   * @type {HTMLAnchorElement}
   */
    let loginButton;
    let isMobileMenuOpen = false;

    function toggleMobileMenu() {
        isMobileMenuOpen = !isMobileMenuOpen;
    }
</script>

<nav>
  <ul>
    <li class="nav-left">
      <div class="home-icon">
        <a href="/">
            <img src={logo} alt="Gator Exchange">
        </a>
      </div>
      <div class="nav-search-area">
        <PersistentInput storageKey="search-input" placeholder="Search Gator Exchange..." length={60} verticalPadding=0.8em horizontalPadding=0.4em />
        
        <button class="button-golden search-button" on:click={() => window.location.href = '/search'}>
            <MaterialSymbol name="search" />
        </button>
      </div>
    </li>
    <li class="nav-right">
      <a bind:this={loginButton} href="/login" class="button-navbar button-transparent">Login</a>
      <Dropdown triggerElement={loginButton} position="top" align="start">
        <div class="dropdown-content">
          <div class="dropdown-item">
            <h5>Registered Users</h5>
            <p>Have an account? sign in now</p>
            <a href="/login">Login</a>
          </div>
        </div>
      </Dropdown>
      <a href="/listing/create" class="button-navbar button-golden">
        <MaterialSymbol name="add_circle" />Create Listing</a>
      <button class="mobile-menu-button" on:click={toggleMobileMenu}>
        <MaterialSymbol name={isMobileMenuOpen ? "close" : "menu"} />
      </button>
    </li>
  </ul>
  <div class="mobile-menu" class:open={isMobileMenuOpen}>
    <a href="/login" class="mobile-menu-item">Login</a>
    <a href="/listing/create" class="mobile-menu-item">Create Listing</a>
  </div>
</nav>

<style>
  .nav-left {
    display: flex;
    flex-direction: row;
    justify-content: space-between;
    min-width: 75%;
    height: 100%;
  }

  .nav-right {
    display: flex;
    align-items: center;
    gap: 0.3em;
  }

  .button-navbar {
    padding: 0 1.5em;
    min-height: 2.8em;
    font-size: 12pt;
    display: flex;
    flex-direction: row;
    justify-content: center;
    align-items: center;
    text-align: center;
  }

  .button-transparent {
    background-color: transparent;
    border: 0.1em solid lightgray;
    color: white
  }

  .button-golden {
    background-color: #fc3;
    border: 0;
    color: black;
  }

  .home-icon {
    height: 100%;
    display: flex;
    flex-direction: column;
    justify-content: center;
    padding: 0 2em 0 0.4em;
  }

  .home-icon img {
    height: 100%;
    max-height: 5em;
  }

  a {
    text-decoration: none;
    color: white;
  }

  ul {
    display: flex;
    flex-direction: row;
    justify-content: space-between;
    height: 6em;
    padding: 0;
    padding-right: 2.5em;
    margin: 0;
    width: 100%;
    align-items: center;
  }
  ul > li {
    list-style: none;
    display: flex;
    flex-direction: row;
    gap: 0.3em;
  }

  .nav-search-area {
    align-items: center;
    display: flex;
    flex-direction: row;
    gap: 0.3em;
    flex: 1;
    max-width: 600px;
  }

  .search-button {
    padding: 0.8em 1em;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 4px;
    cursor: pointer;
    transition: background-color 0.2s ease;
  }

  .search-button:hover {
    background-color: goldenrod;
  }

  .mobile-menu-button {
    display: none;
    background: none;
    border: none;
    color: white;
    font-size: 1.5em;
    cursor: pointer;
    padding: 0.5em;
  }

  .mobile-menu {
    display: none;
    background-color: #231161;
    padding: 1em;
    position: absolute;
    top: 6em;
    left: 0;
    right: 0;
    z-index: 1000;
    transform: translateY(-100%);
    transition: transform 0.3s ease;
  }

  .mobile-menu.open {
    transform: translateY(0);
  }

  .mobile-menu-item {
    display: block;
    padding: 1em;
    color: white;
    text-decoration: none;
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
  }

  .mobile-menu-item:last-child {
    border-bottom: none;
  }

  nav {
    background-color: #231161;
    border-bottom: 0.3em solid #140a38;
    align-items: center;
    display: flex;
    position: relative;
  }

  @media screen and (max-width: 768px) {
    .nav-left {
      min-width: auto;
      flex: 1;
    }

    .nav-search-area {
      display: none;
    }

    .mobile-menu-button {
      display: block;
    }

    .mobile-menu {
      display: block;
    }

    .button-navbar {
      display: none;
    }

    .home-icon {
      padding: 0 1em;
    }

    .home-icon img {
      max-height: 4em;
    }

    ul {
      padding-right: 1em;
    }
  }

  @media screen and (max-width: 480px) {
    .home-icon img {
      max-height: 3em;
    }

    ul {
      height: 5em;
    }
  }
</style>
