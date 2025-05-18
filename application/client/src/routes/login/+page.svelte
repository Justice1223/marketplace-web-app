<script>
    import { local } from "$lib/origin";
    import Cookies from 'js-cookie'
    import { goto } from "$app/navigation";
    import { onMount } from "svelte";

    import {whoami} from "$lib/requests.js"
    import FormErrors from "$lib/components/FormErrors.svelte";

  let email = $state("");
  let password = $state("");
  /**
     * @type any
     */
  let formErrors = $state({});

  /**
     * @param {{ preventDefault: () => void; }} event
     */
  async function login(event) {
      event.preventDefault();
      console.log(email);
      console.log(password);

      const form = new FormData();
      form.append("email", email);
      form.append("password", password);
      
      const csrfToken = Cookies.get("csrf_access_token");
      const response = await fetch(`${local}/api/auth/login`, {
            method: "POST",
            credentials: "include",
            headers: {
                'X-CSRF-TOKEN': csrfToken,
            },
            body: form
        })

        if (!response.ok) {
            const data = await response.json();
            formErrors = data.errors || {"message": ["Incorrect Login information"]};
            console.log($state.snapshot(formErrors));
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

<main class="login-container">
  <div class="login-card">
    <h1>Welcome Back</h1>
    <p class="subtitle">Please enter your details to sign in</p>

    <form onsubmit={login} >
  <FormErrors bind:errors={formErrors} />
      <div class="input-group">
        <label for="email">Email</label>
        <input 
          id="email"
          type="email"
          name="email"
          placeholder="Enter your email" 
          bind:value={email}
          required
        />
      </div>

      <div class="input-group">
        <label for="password">Password</label>
        <input 
          id="password"
          type="password" 
          name="password"
          placeholder="Enter your password" 
          bind:value={password}
          required
        />
      </div>

      <div class="extra-links">
        <a href="/" class="forgot">Forgot Password?</a>
      </div>

      <button type="submit" class="login-button">Sign In</button>
    </form>

    <div class="signup">
      Don't have an account? <a href="register">Sign up here</a>
    </div>
  </div>
</main>

<style>
  :global(body) {
    margin: 0;
    min-height: 100vh;
  }

  .login-container {
    min-height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 2rem;
  }

  .login-card {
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

  input {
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
    border-color: #4299e1;
    box-shadow: 0 0 0 3px rgba(66, 153, 225, 0.1);
  }

  input::placeholder {
    color: #a0aec0;
  }

  .extra-links {
    text-align: right;
    margin-bottom: 1.5rem;
  }

  .login-button {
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

  .login-button:hover {
    background: gold;
  }

  .extra-links a, .signup a {
    text-decoration: none;
    font-weight: 500;
    transition: color 0.2s ease;
  }

  .extra-links a:hover, .signup a:hover {
    color: goldenrod;
  }

  .signup {
    margin-top: 2rem;
    text-align: center;
    color: #718096;
    font-size: 0.875rem;
  }
</style>
