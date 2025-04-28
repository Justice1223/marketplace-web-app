<script>
  import MaterialSymbol from "$lib/components/MaterialSymbol.svelte";
  import { onMount } from "svelte";

  let userProfile = {
    name: "Samanta Doe",
    joinedDate: "February 06, 2017",
    avatar: "/image/placeholder.jpg",
  };

  let listings = [
    {
      title: "Macbook Pro 15inch",
      image: "/image/placeholder.jpg",
      postedOn: "Jun 27, 2017",
      status: "Available",
      location: "Manzanita, SFSU",
      category: "Laptops",
    },
    {
      title: "Study Table Combo",
      image: "/image/placeholder.jpg",
      postedOn: "Feb 12, 2017",
      status: "Sold",
      location: "J Paul Leonard Library, SFSU",
      category: "Laptops",
    },
  ];

  let stats = {
    favoriteAds: 5,
    archivedAds: 12,
    pendingApproval: 23,
  };

  let messages = [
    {
      sender: "John Smith",
      content: "Is the Macbook Pro still available?",
      timestamp: "2 hours ago",
      listing: "Macbook Pro 15inch"
    },
    {
      sender: "Sarah Johnson",
      content: "I'm interested in the Study Table Combo",
      timestamp: "1 day ago",
      listing: "Study Table Combo"
    }
  ];
</script>

<div class="dashboard-container">
  <!-- User Profile Section -->
  <div class="profile-section">
    <div class="profile-card">
      <img
        src={userProfile.avatar}
        alt={userProfile.name}
        class="profile-avatar"
      />
      <h2>{userProfile.name}</h2>
      <p>Joined {userProfile.joinedDate}</p>
      <button class="edit-profile-btn">Edit Profile</button>
    </div>

    <!-- Sidebar Navigation -->
    <nav class="dashboard-nav">
      <button class="nav-item active">
        <span class="icon"><MaterialSymbol name="bar_chart" /></span>
        My Stats
      </button>
      <button class="nav-item">
        <span class="icon"><MaterialSymbol name="shopping_cart" /></span>
        <span>Sold Listings</span>
        <span class="count">{stats.archivedAds}</span>
      </button>
      <button class="nav-item">
        <span class="icon"><MaterialSymbol name="pending_actions" /></span>
        <span>Pending Sales</span>
        <span class="count">{stats.pendingApproval}</span>
      </button>
    </nav>
    <nav class="dashboard-nav">
      <button class="nav-item active">
        Account Actions
      </button>
      <button class="nav-item">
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
      <h2>Recent Messages</h2>
      <div class="messages-list">
        {#each messages as message}
          <div class="message-item">
            <div class="message-header">
              <span class="sender">{message.sender}</span>
              <span class="timestamp">{message.timestamp}</span>
            </div>
            <div class="message-content">{message.content}</div>
            <div class="message-listing">Re: {message.listing}</div>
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
      {#each listings as listing}
        <div class="table-row">
          <a href="/listing" class="col">
            <img
              src={listing.image}
              alt={listing.title}
              class="product-thumbnail"
            />
          </a>
          <a href="/listing" class="col product-info">
            <h3>{listing.title}</h3>
            <div class="details">
              <p>Posted on: {listing.postedOn}</p>
              <p class="status">
                Status: <span
                  class={listing.status === "Available" ? "active" : "inactive"}
                  >{listing.status}</span
                >
              </p>
              <p>Location: {listing.location}</p>
            </div>
          </a>
          <div class="col">{listing.category}</div>
          <div class="col actions">
            <a href="/listing" class="action-btn view" title="View"
              ><MaterialSymbol name="visibility" /></a
            >
            <a href="/listing/create" class="action-btn edit" title="Edit"
              ><MaterialSymbol name="edit" /></a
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
  }

  .message-item:last-child {
    border-bottom: none;
  }

  .message-header {
    display: flex;
    justify-content: space-between;
    margin-bottom: 0.5rem;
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
</style>
