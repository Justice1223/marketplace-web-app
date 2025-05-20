<script>
    import {onMount} from "svelte";
    import {local} from "$lib/origin.js";
    import {whoami} from "$lib/requests.js";
    import {goto} from "$app/navigation";
    import Cookies from 'js-cookie';

    import FormErrors from "$lib/components/FormErrors.svelte";

    let form = $state();
    let formErrors = $state({});
    /**
   * @param {{ preventDefault: () => void; }} e
   */
    async function handleRegister(e) {
      e.preventDefault();

      const formData = new FormData(form);
      
      const csrfToken = Cookies.get("csrf_access_token");
      const response = await fetch(`${local}/api/auth/register`, {
            method: "POST",
            credentials: "include",
            headers: {
                'X-CSRF-TOKEN': csrfToken,
            },
            body: formData
        })

        if (!response.ok) {
            const data = await response.json();
            formErrors = data.errors || {"message": ["Incorrect Registration information"]};
        } else {
            location.reload();
        }
    }


   onMount(async () => {
        const csrfToken = Cookies.get("csrf_access_token");
        const userInfo = await whoami(csrfToken);


        if (userInfo.user_details) {
            goto(`/dashboard/${userInfo.user_details.user_id}`);
        }
    })
</script>

<main class="register-container">
  <div class="register-card">
    <h1>Create Account</h1>
    <p class="subtitle">Join us to get started</p>

    <form onsubmit={handleRegister} bind:this={form}>
      <FormErrors bind:errors={formErrors} />
      <div class="input-group">
        <label for="email">Email</label>
        <input 
          id="email"
          type="email" 
          name="email"
          placeholder="Enter your email" 
          required
        />
      </div>

      <div class="input-group">
        <label for="password">Password</label>
        <input 
          id="password"
          type="password" 
          name="password"
          placeholder="Create a password" 
          required
        />
      </div>

      <div class="input-group">
        <label for="confirmPassword">Confirm Password</label>
        <input 
          id="confirmPassword"
          type="password"
          name="verify_password"
          placeholder="Confirm your password" 
          required
        />
      </div>

      <div class="checkbox-container">
        <input 
          type="checkbox" 
          id="terms" 
          name="accepted_terms"
        />
        <label for="terms">I agree to the terms and services</label>
      </div>

      <p class="mandatory-text">All fields are mandatory. Please fill out each field correctly.</p>
      <button type="submit" class="register-button">Create Account</button>
    </form>

    <div class="login-link">
      Already have an account? <a href="/login">Sign in here</a>
    </div>
  </div>
</main>

<style>
  :global(body) {
    margin: 0;
    min-height: 100vh;
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
  }

  .register-container {
    min-height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 2rem;
  }

  .register-card {
    background: white;
    padding: 2.5rem;
    border-radius: 16px;
    box-shadow: 0 10px 25px rgba(0, 0, 0, 0.1);
    width: 100%;
    max-width: 420px;
  }

  h1 {
    margin: 0 0 0.5rem 0;
    color: #2d3748;
    font-size: 2rem;
    font-weight: 700;
  }

  .subtitle {
    color: #718096;
    margin: 0 0 2rem 0;
    font-size: 1rem;
  }

  .input-group {
    margin-bottom: 1.5rem;
    text-align: left;
  }

  label {
    display: block;
    margin-bottom: 0.5rem;
    color: #4a5568;
    font-size: 0.875rem;
    font-weight: 500;
  }

  input[type="email"],
  input[type="password"] {
    width: 100%;
    padding: 0.875rem 1rem;
    border: 2px solid #e2e8f0;
    border-radius: 8px;
    font-size: 1rem;
    transition: all 0.2s ease;
    box-sizing: border-box;
  }

  input:focus {
    outline: none;
    border-color: goldenrod;
    box-shadow: 0 0 0 3px rgba(218, 165, 32, 0.1);
  }

  input::placeholder {
    color: #a0aec0;
  }

  .checkbox-container {
    display: flex;
    align-items: center;
    margin-bottom: 1.5rem;
  }

  .checkbox-container input[type="checkbox"] {
    width: auto;
    margin-right: 0.75rem;
  }

  .checkbox-container label {
    margin: 0;
    font-size: 0.875rem;
    color: #4a5568;
  }

  .error {
    color: #e53e3e;
    font-size: 0.875rem;
    margin-bottom: 1rem;
    text-align: left;
  }

  .mandatory-text {
    color: #555;
    font-size: 0.875rem;
    margin-bottom: 1rem;
    text-align: left;
  }

  .register-button {
    width: 100%;
    padding: 1rem;
    background: goldenrod;
    color: white;
    border: none;
    border-radius: 8px;
    font-size: 1rem;
    font-weight: 600;
    cursor: pointer;
    transition: background-color 0.2s ease;
  }

  .register-button:hover {
    background: gold;
  }

  .login-link {
    margin-top: 2rem;
    text-align: center;
    color: #718096;
    font-size: 0.875rem;
  }

  .login-link a {
    text-decoration: none;
    font-weight: 500;
    transition: color 0.2s ease;
  }

  .login-link a:hover {
    color: gold;
  }
</style>
  
