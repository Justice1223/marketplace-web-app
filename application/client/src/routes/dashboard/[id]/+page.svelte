<script>
  import MaterialSymbol from "$lib/components/MaterialSymbol.svelte";
  import { onMount } from "svelte";
  import placeholder from "$lib/images/placeholder.jpg"

  import { goto } from "$app/navigation";

  import {logout, getUserPublic, getCategory} from "$lib/requests.js"
  import {image_base, local} from "$lib/origin.js"
  import Cookies from 'js-cookie'
  import {whoami, fetchOrDefault} from "$lib/requests.js"
    import Modal from "$lib/components/Modal.svelte";

  let data = $state({});
  let showModal = $state(false);
  let activeMessage = $state(null);

  const modes = {
    RESPONDER: 1,
    SENDER: 2
  };
  let listings = $state([]);

  let recievedMessages = $state([]);

  let activeMessageText = $state("");
  let activeMessageMode = $state(modes.SENDER);
  let sentMessages = $state([]);

  let profileURL = $derived(data.profile_avatar ? `${image_base}/${data.profile_avatar}` : "");
  function titleFor(status) {
      switch (status) {
          case 0:
            return "Awaiting Response";
          case 1:
            return "Accepted";
          case 2:
            return "Denied";
      }
  }

  function colorFor(status) {
      switch (status) {
          case 0:
            return "orange";
          case 1:
            return "green";
          case 2:
            return "red";
      }
  }
  onMount(async () => {
      const csrfToken = Cookies.get("csrf_access_token");
      const user = await whoami(csrfToken);

      if (!user.user_details) {
          goto("/login");
      }

      data = await getUserPublic(user.user_details.user_id);
      listings = await fetchOrDefault(`/api/listing/user/${user.user_details.user_id}`, []);
      recievedMessages = await fetchOrDefault(`/api/message/user/${user.user_details.user_id}`, []);
      sentMessages = await fetchOrDefault(`/api/message/user/from/${user.user_details.user_id}`, []);
      console.log($state.snapshot(sentMessages));

      listings.forEach(async (value) => {
        value.category = await getCategory(value.category_id);
      })
  });

  async function deleteMessage(messageId) {
    const csrfToken = Cookies.get("csrf_access_token");
    const response = await fetch(`${local}/api/message/${messageId}`, {
      method: 'DELETE',
      credentials: "include",
      headers: {
        "X-CSRF-TOKEN": csrfToken,
      }
    });

    if (response.ok) {
      sentMessages = sentMessages.filter(msg => msg.message_id !== messageId);
    } else {
      alert("Failed to delete message");
    }
  }

  async function respondToMessage(messageId, accepted) {
    const csrfToken = Cookies.get("csrf_access_token");
    const response = await fetch(`${local}/api/message/${messageId}`, {
      method: 'PUT',
      credentials: "include",
      headers: {
        "X-CSRF-TOKEN": csrfToken,
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ accepted })
    });

    if (response.ok) {
      recievedMessages = recievedMessages.filter(msg => msg.message_id !== messageId);
    } else {
      alert("Failed to respond to message");
    }
  }

  function openMessage(message, mode) {
    activeMessage = message;
    activeMessageText = message.message_text;
    activeMessageMode = mode;
    showModal = true;
  }

  async function handleLogout() {
    const logoutSuccess = await logout(null);

    if (logoutSuccess.ok) {
        location.reload();
    } else {
          console.log(await logoutSuccess.json());
          alert("error logging out");
    }
  }
</script>

<div class="dashboard-container">
  <Modal bind:show={showModal}>
    <button onclick={() => showModal = false}><MaterialSymbol name="close" /></button>
    <textarea disabled value={activeMessageText}></textarea>
    {#if activeMessageMode == modes.RESPONDER}
      <div class="message-actions">
        <button class="accept-btn" onclick={() => respondToMessage(activeMessage.message_id, true)}>Accept</button>
        <button class="decline-btn" onclick={() => respondToMessage(activeMessage.message_id, false)}>Decline</button>
      </div>
      {:else if activeMessageMode == modes.SENDER}
      <div class="message-actions">
        <button class="delete-btn" onclick={() => deleteMessage(activeMessage.message_id)}>Delete Message</button>
      </div>
    {/if}
  </Modal>
  <!-- User Profile Section -->
  <div class="profile-section">
    <div class="profile-card">
      <img
        src={profileURL ?? placeholder}
        alt={data?.username || "Unknown"}
        class="profile-avatar"
      />
      <h2>{data?.username || "Unknown"}</h2>
      <p>Joined {data?.registration_date || "Unknown"}</p>
      <button class="edit-profile-btn">Edit Profile</button>
    </div>

    <!-- Sidebar Navigation -->
    <nav class="dashboard-nav">
      <button class="nav-item active">
        Account Actions
      </button>
      <button class="nav-item logout-btn" onclick={handleLogout}>
        <span class="icon"><MaterialSymbol name="logout" /></span>
        Logout
      </button>
      <button class="nav-item delete-account">
        <span class="icon"><MaterialSymbol name="delete" /></span>
        Delete Account
      </button>
    </nav>
  </div>

  <!-- Listings Section -->
  <div class="listings-section">
    <!-- Messages Box -->
    <div class="messages-box">
      <h2>Received Messages</h2>
      <div class="messages-list">
      {#if recievedMessages.length === 0}
        <h3>No outstanding messages...</h3>
      {/if}
        {#each recievedMessages as message}
          <div class="message-item">
            <div class="message-header">
              <span class="sender">From: <a href="/dashboard/{message.sender.user_id}">{message.sender.username}</a></span>
              <span class="right-info">
                <span class="timestamp">Location: {message.location.location_name}</span>
                <span class="timestamp">{message.sent_at}</span>
              </span>
            </div>
            <div class="message-content">{message.message_text}</div>
            <div class="message-listing">Re: {message.listing.prod_name}</div>
            <div class="message-actions">
              <button class="accept-btn">Accept</button>
              <button class="decline-btn">Decline</button>
            </div>
          </div>
        {/each}
      </div>
            </div>
    <div class="messages-box">
      <h2>Sent Messages</h2>
      <div class="messages-list">
      {#if sentMessages.length === 0}
        <h3>No outstanding messages...</h3>
      {/if}
        {#each sentMessages as message}
          <div class="message-item">
            <div class="message-header">
              <span class="sender">To: <a href="/dashboard/{message.receiver.user_id}">{message.receiver.username}</a></span>
              <span class="timestamp">{message.sent_at}</span>
              <span class="timestamp">Location: {message.location.location_name}</span>
              <span style="color: {colorFor(message.is_read)}">{titleFor(message.is_read)}</span>
            </div>
            <div class="message-content">{message.message_text}</div>
            <div class="message-listing">Re: {message.listing.prod_name}</div>
            <div class="message-actions">
              <button class="delete-btn">Delete</button>
            </div>
          </div>
        {/each}
      </div>
    </div>

    <h2>My Listings</h2>
    <div class="listings-table">
      <div class="table-header">
        <div class="col">IMAGE</div>
        <div class="col">PRODUCT TITLE</div>
        <div class="col">CATEGORY</div>
        <div class="col">ACTION</div>
      </div>
      {#if listings.length === 0}
        <h3>No listings posted yet...</h3>
      {/if}
      {#each listings as listing}
        <div class="table-row">
          <a href="/listing" class="col">
            <img
              src={listing.prod_images}
              alt={listing.prod_name}
              class="product-thumbnail"
            />
          </a>
          <a href="/listing/{listing.listing_id}" class="col product-info">
            <h3>{listing.prod_name}</h3>
            <div class="details">
              <p>Title: {listing.header_text}</p>
              <p>Posted on: {listing.listing_date}</p>
              <p class="status">
                Status: <span
                  class={listing.verified === "Y" ? "active" : "inactive"}
                  >{listing.verified === "Y" ? "Verified" : "Awaiting Verification"}</span
                >
              </p>
            </div>
          </a>
          <div class="col">{listing.category?.category_name ?? "unknown"}</div>
          <div class="col actions">
            <a href="/listing/{listing.listing_id}" class="action-btn view" title="View"
              ><MaterialSymbol name="visibility" /></a
            >
            <button class="action-btn delete" title="Delete"
              ><MaterialSymbol name="delete" /></button
            >
          </div>
        </div>
      {/each}
    </div>
  </div>
</div>

<style>
  .dashboard-container {
    display: flex;
    gap: 2rem;
    padding: 2rem;
    max-width: 1400px;
    margin: 0 auto;
  }

  .profile-section {
    flex: 0 0 300px;
  }

  .profile-card {
    background: white;
    border-radius: 8px;
    padding: 2rem;
    text-align: center;
    box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
    margin-bottom: 2rem;
  }

  .profile-avatar {
    width: 120px;
    height: 120px;
    border-radius: 50%;
    margin-bottom: 1rem;
  }

  .edit-profile-btn {
    background: var(--primary-color);
    color: white;
    border: none;
    padding: 0.5rem 1.5rem;
    border-radius: 4px;
    cursor: pointer;
    margin-top: 1rem;
  }

  .edit-profile-btn:hover {
    background: goldenrod;
  }

  .inactive {
    color: #dc3545;
  }

  .dashboard-nav {
    background: white;
    border-radius: 8px;
    overflow: hidden;
    box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
  }

  .nav-item {
    display: flex;
    align-items: center;
    width: 100%;
    padding: 1rem;
    border: none;
    background: none;
    text-align: left;
    cursor: pointer;
    border-bottom: 1px solid #eee;
    color: black;
  }

  .nav-item.active {
    background: var(--primary-color);
    color: white;
  }

  .nav-item .icon {
    margin-right: 0.5rem;
  }

  .nav-item .count {
    margin-left: auto;
    background: #e9ecef;
    padding: 0.2rem 0.5rem;
    border-radius: 12px;
    font-size: 0.8rem;
  }

  .delete-account {
    color: #dc3545;
  }

  .listings-section {
    flex: 1;
    background: white;
    border-radius: 8px;
    padding: 2rem;
    box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
  }

  .messages-box {
    margin-bottom: 2rem;
    border: 1px solid #eee;
    border-radius: 8px;
    overflow: hidden;
  }

  .messages-list {
    max-height: 300px;
    overflow-y: auto;
  }

  .message-item {
    padding: 1rem;
    border-bottom: 1px solid #eee;
    position: relative;
  }

  .message-item:last-child {
    border-bottom: none;
  }

  .message-header {
    display: flex;
    justify-content: space-between;
    margin-bottom: 0.5rem;
    align-items: flex-start;
  }

  .sender {
    font-weight: bold;
  }

  .timestamp {
    color: #666;
    font-size: 0.9rem;
  }

  .message-content {
    margin-bottom: 0.5rem;
  }

  .message-listing {
    font-size: 0.9rem;
    color: #666;
  }

  .listings-table {
    width: 100%;
    margin-top: 2rem;
  }

  .table-header {
    display: grid;
    grid-template-columns: 100px 1fr 150px 120px;
    padding: 1rem;
    background: #f8f9fa;
    border-radius: 8px 8px 0 0;
    font-weight: bold;
  }

  .table-row {
    display: grid;
    grid-template-columns: 100px 1fr 150px 120px;
    padding: 1rem;
    border-bottom: 1px solid #eee;
    align-items: center;
  }

  .product-thumbnail {
    width: 80px;
    height: 80px;
    object-fit: cover;
    border-radius: 4px;
  }

  .product-info h3 {
    margin: 0 0 0.5rem 0;
    color: black;
    font-size: 14pt;
    font-weight: 400;
  }

  .details {
    font-size: 0.9rem;
    color: #6c757d;
  }

  .status .active {
    color: #28a745;
  }

  .actions {
    display: flex;
    gap: 0.5rem;
  }

  .action-btn {
    background: none;
    border: none;
    cursor: pointer;
    font-size: 1.2rem;
    padding: 0.3rem;
    border-radius: 4px;
  }

  .action-btn:hover {
    background: #f8f9fa;
  }

  .view-message-btn {
    position: absolute;
    right: 1rem;
    top: 50%;
    transform: translateY(-50%);
    display: flex;
    align-items: center;
    gap: 0.5rem;
    padding: 0.5rem 1rem;
    background: transparent;
    color: black;
    border: none;
    border-radius: 4px;
    cursor: pointer;
  }

  .message-actions {
    display: flex;
    gap: 0.5rem;
    margin-top: 0.5rem;
  }

  .view-btn {
    background: var(--primary-color);
    color: white;
    border: none;
    padding: 0.5rem 1rem;
    border-radius: 4px;
    cursor: pointer;
  }

  .accept-btn {
    background: #28a745;
    color: white;
    border: none;
    padding: 0.5rem 1rem;
    border-radius: 4px;
    cursor: pointer;
  }

  .decline-btn {
    background: #dc3545;
    color: white;
    border: none;
    padding: 0.5rem 1rem;
    border-radius: 4px;
    cursor: pointer;
  }

  .delete-btn {
    background: #dc3545;
    color: white;
    border: none;
    padding: 0.5rem 1rem;
    border-radius: 4px;
    cursor: pointer;
  }

  .view-btn:hover {
    background: goldenrod;
  }

  .accept-btn:hover {
    background: #218838;
  }

  .decline-btn:hover {
    background: #c82333;
  }

  .delete-btn:hover {
    background: #c82333;
  }

  .logout-btn {
    transition: all 0.3s ease;
  }

  .logout-btn:hover {
    background-color: #dc3545;
    color: white;
    transform: translateX(5px);
  }

  .logout-btn .icon {
    transition: transform 0.3s ease;
  }

  .logout-btn:hover .icon {
    transform: translateX(3px);
  }

  /* Mobile Responsive Styles */
  @media screen and (max-width: 1024px) {
    .dashboard-container {
      flex-direction: column;
      padding: 1rem;
      gap: 1rem;
    }

    .profile-section {
      flex: none;
      width: 100%;
    }

    .profile-card {
      padding: 1.5rem;
    }

    .profile-avatar {
      width: 100px;
      height: 100px;
    }

    .listings-section {
      padding: 1rem;
    }

    .messages-box {
      margin-bottom: 1rem;
    }

    .message-item {
      padding: 0.75rem;
    }

    .message-content {
      font-size: 0.9rem;
    }

    .message-listing {
      font-size: 0.8rem;
    }

    .table-header {
      display: none;
    }

    .table-row {
      display: flex;
      flex-direction: column;
      padding: 1rem;
      gap: 1rem;
      border: 1px solid #eee;
      border-radius: 8px;
      margin-bottom: 1rem;
    }

    .table-row .col {
      width: 100%;
    }

    .product-thumbnail {
      width: 100%;
      height: 200px;
      object-fit: cover;
    }

    .actions {
      justify-content: flex-end;
    }

    .nav-item {
      padding: 0.75rem 1rem;
    }

    .nav-item .icon {
      font-size: 1.2rem;
    }
  }

  @media screen and (max-width: 480px) {
    .profile-avatar {
      width: 80px;
      height: 80px;
    }

    .product-thumbnail {
      height: 150px;
    }

    .details {
      font-size: 0.8rem;
    }

    .action-btn {
      font-size: 1rem;
    }

    .message-header {
      flex-direction: column;
      gap: 0.25rem;
    }

    .timestamp {
      font-size: 0.8rem;
    }

    .message-content {
      font-size: 0.85rem;
    }
  }

  .date-under-location {
    display: block;
    margin-left: 0;
    margin-top: 0.2rem;
    font-size: 0.9rem;
    color: #888;
  }

  .right-info {
    display: flex;
    flex-direction: column;
    align-items: flex-end;
    margin-left: auto;
    min-width: 140px;
  }
  .right-info .timestamp + .timestamp {
    margin-top: 0.5rem;
  }
</style>
