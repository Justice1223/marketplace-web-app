<script>
  let email = '';
  let password = '';

  function handleLogin() {
    alert(`Logged in with:\nEmail: ${email}\nPassword: ${password}`);
  }
</script>

<!-- Navigation -->
<nav class="nav">
  <a href="/" class="logo">🏠</a>
</nav>

<!-- Login Container -->
<main class="login-container">
  <h1>Login</h1>

  <input type="email" placeholder="Email" bind:value={email} />
  <input type="password" placeholder="Password" bind:value={password} />
<!-- Not having reset password page yet -->
  <div class="extra-links">
    <a href="/" class="forgot">Forgot Password?</a>
  </div>

  <button on:click={handleLogin}>Login</button>

  <div class="signup">
    Don’t have an account? <a href="Register">Sign up here.</a>
  </div>
</main>

<style>
  .nav {
    background: #f5f5f5;
    padding: 1rem;
    border-bottom: 1px solid #ddd;
  }

  .logo {
    font-weight: bold;
  }

  .login-container {
    max-width: 400px;
    margin: 5rem auto;
    padding: 2rem;
    text-align: center;
    box-shadow: 0 0 10px rgba(0, 0, 0, 0.05);
    border-radius: 8px;
  }

  input {
    display: block;
    width: 100%;
    padding: 0.75rem;
    margin: 0.75rem 0;
    border: 1px solid #ccc;
    border-radius: 6px;
    font-size: 1rem;
  }

  button {
    padding: 0.75rem 1.5rem;
    font-size: 1rem;
    background-color: white;
    border: 1px solid #ccc;
    border-radius: 6px;
    cursor: pointer;
    margin-top: 1rem;
  }

  .extra-links, .signup {
    margin-top: 0.75rem;
    font-size: 0.85rem;
  }

  .extra-links a, .signup a {
    color: #007BFF;
    text-decoration: none;
  }

  .extra-links a:hover, .signup a:hover {
    text-decoration: underline;
  }
</style>
