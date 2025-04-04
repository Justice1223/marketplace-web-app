<script>
    let email = '';
    let password = '';
    let confirmPassword = '';
    let agreed = false;
    let errorMessage = '';
  
    function handleRegister() {
      if (!agreed) {
        errorMessage = "You must agree to the terms and services.";
        return;
      }
  
      if (password !== confirmPassword) {
        errorMessage = "Passwords do not match.";
        return;
      }
  
      errorMessage = '';
      alert(`Registered with:\nEmail: ${email}`);
    }
  </script>
  
  <!-- Navigation -->
  <nav class="nav">
    <a href="/" class="logo">🏠</a>
  </nav>  
  
  <!-- Register Form -->
  <main class="register-container">
    <h1>Register</h1>
  
    <input type="email" placeholder="Email" bind:value={email} />
    <input type="password" placeholder="Password" bind:value={password} />
    <input type="password" placeholder="Verify Password" bind:value={confirmPassword} />
  
    <div class="checkbox-container">
      <input type="checkbox" bind:checked={agreed} id="terms" />
      <label for="terms">I agree to terms and services</label>
    </div>
  
    {#if errorMessage}
      <p class="error">{errorMessage}</p>
    {/if}
  
    <button on:click={handleRegister}>Sign Up</button>
  
    <div class="login-link">
      Already have an account? <a href="/login">Log in here.</a>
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
  
    .register-container {
      max-width: 400px;
      margin: 5rem auto;
      padding: 2rem;
      text-align: center;
      box-shadow: 0 0 10px rgba(0, 0, 0, 0.05);
      border-radius: 8px;
    }
  
    input[type="email"],
    input[type="password"] {
      display: block;
      width: 100%;
      padding: 0.75rem;
      margin: 0.75rem 0;
      border: 1px solid #ccc;
      border-radius: 6px;
      font-size: 1rem;
    }
  
    .checkbox-container {
      display: flex;
      align-items: center;
      margin: 0.75rem 0;
      font-size: 0.9rem;
      justify-content: left;
    }
  
    .checkbox-container input {
      margin-right: 0.5rem;
    }
  
    .error {
      color: red;
      font-size: 0.9rem;
      margin: 0.5rem 0;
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
  
    .login-link {
      margin-top: 1rem;
      font-size: 0.85rem;
    }
  
    .login-link a {
      color: #007BFF;
      text-decoration: none;
    }
  
    .login-link a:hover {
      text-decoration: underline;
    }
  </style>
  